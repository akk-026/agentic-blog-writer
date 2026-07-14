from __future__ import annotations

import re
from datetime import date
from urllib.parse import urlparse

from backend.schemas import Evidence, SearchResult


# ==================================================
# Date Helpers
# ==================================================


def iso_to_date(value: str | None) -> date | None:
    if not value:
        return None

    try:
        return date.fromisoformat(value[:10])
    except Exception:
        return None


# ==================================================
# URL Helpers
# ==================================================


def extract_domain(url: str) -> str:
    try:
        return urlparse(url).netloc.lower()
    except Exception:
        return ""


# ==================================================
# Source Processing
# ==================================================


def deduplicate_sources(
    sources: list[SearchResult],
) -> list[SearchResult]:

    seen_urls = set()
    unique = []

    for source in sources:
        if source.url in seen_urls:
            continue

        seen_urls.add(source.url)
        unique.append(source)

    return unique


def keep_top_sources(
    sources: list[SearchResult],
    limit: int = 5,
) -> list[SearchResult]:

    return sources[:limit]


# ==================================================
# Evidence Builder
# ==================================================


def build_evidence(
    sources: list[SearchResult],
) -> Evidence:

    sources = deduplicate_sources(sources)
    sources = keep_top_sources(sources)

    unique_domains = {
        extract_domain(source.url)
        for source in sources
    }

    sufficient = (
        len(sources) >= 3
        and len(unique_domains) >= 2
    )

    if sufficient:
        reason = "Evidence quality is sufficient."
    else:
        reason = (
            "Too few sources or insufficient domain diversity."
        )

    return Evidence(
        sources=sources,
        source_count=len(sources),
        unique_domains=len(unique_domains),
        sufficient=sufficient,
        reason=reason,
    )


# ==================================================
# Evidence Formatter
# ==================================================


def evidence_to_markdown(
    evidence: Evidence,
) -> str:

    if not evidence.sources:
        return "No external evidence available."

    blocks = []

    for i, source in enumerate(evidence.sources, start=1):

        published = (
            source.published_at.isoformat()
            if source.published_at
            else "Unknown"
        )

        blocks.append(
            f"""### Source {i}
Title: {source.title}
URL: {source.url}
Published: {published}

Summary:
{source.snippet}
"""
        )

    return "\n".join(blocks)


# ==================================================
# Markdown Cleanup
# ==================================================


def clean_markdown(text: str) -> str:

    text = text.strip()

    text = re.sub(
        r"\n{3,}",
        "\n\n",
        text,
    )

    return text


# ==================================================
# Search Retry Decision
# ==================================================


def should_retry_search(
    evidence: Evidence,
    retries: int,
    max_retries: int = 2,
) -> bool:

    if retries >= max_retries:
        return False

    return not evidence.sufficient