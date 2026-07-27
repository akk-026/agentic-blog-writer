from __future__ import annotations

from typing import TypedDict

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_tavily import TavilySearch
from langgraph.graph import END, START, StateGraph
from backend.services.image_generator import generate_images

from backend.llm import get_llm
from backend.prompts import PLANNER_SYSTEM, WRITER_SYSTEM
from backend.schemas import (
    BlogRequest,
    Evidence,
    PlannerOutput,
    SearchResult,
    WriterOutput,
)
from backend.utils import (
    build_evidence,
    clean_markdown,
    deduplicate_sources,
    evidence_to_markdown,
    iso_to_date,
    should_retry_search,
)


# ==================================================
# LangGraph State
# ==================================================


class GraphState(TypedDict):
    request: BlogRequest
    plan: PlannerOutput | None
    search_results: list[SearchResult]
    evidence: Evidence | None
    article: WriterOutput | None
    generated_images: list[str]  
    retries: int
    last_error: str | None


# ==================================================
# LLM + Tool Setup
# ==================================================


llm = get_llm()
planner_llm = llm.with_structured_output(PlannerOutput)
writer_llm = llm.with_structured_output(WriterOutput)

tavily_search = TavilySearch(
    max_results=5,
    topic="general",
    search_depth="basic",
)


# ==================================================
# Small Helpers
# ==================================================


def _request_to_text(request: BlogRequest) -> str:
    parts = [
        f"Topic: {request.topic}",
        f"Audience: {request.audience}",
        f"Tone: {request.tone}",
        f"Blog type: {request.blog_type}",
        f"Target words: {request.target_words}",
    ]
    if request.as_of:
        parts.append(f"As of: {request.as_of.isoformat()}")
    return "\n".join(parts)


def _summarize_previous_context(state: GraphState) -> str:
    evidence = state.get("evidence")

    if evidence is None:
        return "No previous search."

    return (
        f"Previous search completed.\n"
        f"Sufficient: {evidence.sufficient}\n"
        f"Reason: {evidence.reason}\n"
        f"Unique domains: {evidence.unique_domains}\n"
        f"Source count: {evidence.source_count}"
    )



def _normalize_tavily_result(payload: dict) -> list[SearchResult]:
    raw_results = payload.get("results") or []
    normalized: list[SearchResult] = []

    for item in raw_results:
        title = (item.get("title") or "").strip()
        url = (item.get("url") or "").strip()
        snippet = (
            item.get("content")
            or item.get("raw_content")
            or ""
        ).strip()[:500]

        if not title or not url:
            continue

        published_at = None
        for key in ("published_at", "date", "published", "pub_date"):
            value = item.get(key)
            if value:
                published_at = iso_to_date(str(value))
                if published_at:
                    break

        normalized.append(
            SearchResult(
                title=title,
                url=url,
                snippet=snippet,
                published_at=published_at,
            )
        )

    return normalized


# ==================================================
# Planner Node
# ==================================================


def planner_node(state: GraphState) -> dict:
    """
    Decide whether we need search, then produce a structured plan.
    On retries, the planner sees prior evidence and can refine the search.
    """

    request = state["request"]
    retries = state.get("retries", 0)

    system_prompt = (
        PLANNER_SYSTEM
        + "\n\n"
        + "Return JSON matching PlannerOutput.\n"
        + "The `sections` field must be a list of objects with `title` and `target_words`.\n"
        + "If research is needed, generate 2-5 search queries.\n"
        + "If prior evidence was insufficient, revise the queries to be more specific.\n"
    )

    user_prompt = (
        f"{_request_to_text(request)}\n\n"
        f"Retry count: {retries}\n\n"
        f"{_summarize_previous_context(state)}\n\n"
        "Create a blog plan with:\n"
        "- a strong title\n"
        "- whether research is needed\n"
        "- search queries if needed\n"
        "- 5-8 sections\n"
        "- section target words that roughly sum to the requested total\n"
        "- writing notes for the writer\n"
    )

    plan = planner_llm.invoke(
        [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ]
    )

    return {"plan": plan}


def route_from_planner(state: GraphState) -> str:
    """
    If research is needed, go search. Otherwise, write immediately.
    """
    plan = state.get("plan")
    if plan is None:
        return "writer"

    if plan.needs_research and plan.search_queries:
        return "search"

    return "writer"


# ==================================================
# Search Node
# ==================================================


def search_node(state: GraphState) -> dict:
    """
    Run Tavily searches for the planner's queries and normalize the results.
    """
    plan = state.get("plan")
    if plan is None:
        return {"search_results": [], "evidence": None}

    queries = [q.strip() for q in plan.search_queries if q.strip()]
    if not queries:
        return {"search_results": [], "evidence": None}

    all_results: list[SearchResult] = []

    for query in queries:
        payload = tavily_search.invoke({"query": query})
        normalized = _normalize_tavily_result(payload)
        all_results.extend(normalized)
        evidence = build_evidence(all_results)
        if evidence.sufficient:
            break
    all_results = deduplicate_sources(all_results)
    evidence = build_evidence(all_results)

    return {
        "search_results": all_results,
        "evidence": evidence,
    }


# ==================================================
# Evidence Evaluation Node
# ==================================================


def evidence_node(state: GraphState) -> dict:
    """
    Decide whether the current evidence is good enough.
    If not, we increment retries and send the graph back to the planner.
    """
    evidence = state.get("evidence")
    retries = state.get("retries", 0)

    if evidence is None:
        return {"retries": retries + 1}

    if should_retry_search(evidence, retries=retries, max_retries=2):
        return {"retries": retries + 1}

    return {"retries": retries}


def route_after_evidence(state: GraphState) -> str:
    """
    If evidence is sufficient, go to writer.
    If not, either re-plan or stop retrying and write with what we have.
    """
    evidence = state.get("evidence")
    retries = state.get("retries", 0)

    if evidence is None:
        return "planner"

    if evidence.sufficient:
        return "writer"

    if retries < 2:
        return "planner"

    return "writer"

# ==================================================
# Writer Node
# ==================================================


def _sections_to_text(plan: PlannerOutput) -> str:
    lines = []
    for i, section in enumerate(plan.sections, start=1):
        lines.append(
            f"{i}. {section.title} — ~{section.target_words} words"
        )
    return "\n".join(lines)


def writer_node(state: GraphState) -> dict:
    """
    Write the final blog article using the plan plus evidence.
    """
    request = state["request"]
    plan = state.get("plan")
    evidence = state.get("evidence")

    if plan is None:
        empty = WriterOutput(
            markdown="# Draft unavailable\n\nThe planner did not produce a plan.",
            seo_title=request.topic,
            meta_description="",
            image_prompts=[],
        )
        return {"article": empty}

    evidence_text = (
        evidence_to_markdown(evidence)
        if evidence is not None
        else "No external evidence available."
    )

    system_prompt = (
        WRITER_SYSTEM
        + "\n\n"
        + "Return ONLY structured JSON matching WriterOutput.\n"
        + "Write in clean markdown with headings for each section.\n"
        + "If evidence exists, cite it naturally in the prose.\n"
        + "Do not invent current facts.\n"
    )
    writing_notes = (
    "\n- ".join(plan.writing_notes)
    if plan.writing_notes
    else "None"
)
    user_prompt = f"""
Blog request:
{_request_to_text(request)}

Planned title:
{plan.title}

Article outline:
{_sections_to_text(plan)}

Writing notes:
- {writing_notes}

Evidence:
{evidence_text}

Instructions:
- Write a complete markdown blog post.
- Use one heading per outline section.
- Respect the target word count as closely as possible.
- Make the introduction and conclusion concise.
- Keep the tone aligned with the request.
"""

    article: WriterOutput = writer_llm.invoke(
        [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ]
    )

    article = WriterOutput(
        markdown=clean_markdown(article.markdown),
        seo_title=article.seo_title.strip(),
        meta_description=article.meta_description.strip(),
        image_prompts=[p.strip() for p in article.image_prompts if p.strip()],
    )

    return {"article": article}

def image_node(state: GraphState) -> dict:
    """
    Generate images for the blog.
    """

    article = state.get("article")

    if article is None:
        return {"generated_images": []}

    if not article.image_prompts:
        return {"generated_images": []}

    images = generate_images(article.image_prompts)

    return {
        "generated_images": images
    }

# ==================================================
# Initial State Helper
# ==================================================


def create_initial_state(request: BlogRequest) -> GraphState:
    return {
        "request": request,
        "plan": None,
        "search_results": [],
        "evidence": None,
        "article": None,
        "generated_images": [],
        "retries": 0,
        "last_error": None,
    }


# ==================================================
# Build Graph
# ==================================================


builder = StateGraph(GraphState)

builder.add_node("planner", planner_node)
builder.add_node("search", search_node)
builder.add_node("evidence", evidence_node)
builder.add_node("writer", writer_node)
builder.add_node("image", image_node)

builder.add_edge(START, "planner")

builder.add_conditional_edges(
    "planner",
    route_from_planner,
    {
        "search": "search",
        "writer": "writer",
    },
)

builder.add_edge("search", "evidence")

builder.add_conditional_edges(
    "evidence",
    route_after_evidence,
    {
        "planner": "planner",
        "writer": "writer",
    },
)

builder.add_edge("writer", "image")
builder.add_edge("image", END)

app = builder.compile()