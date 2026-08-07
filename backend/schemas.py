from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


# ==================================================
# User Request
# ==================================================


class BlogRequest(BaseModel):
    topic: str = Field(..., min_length=3)

    audience: str = "General audience"

    tone: str = "Professional"

    blog_type: Literal[
        "tutorial",
        "guide",
        "comparison",
        "news",
        "opinion",
        "listicle",
    ] = "guide"

    target_words: int = Field(
        default=1200,
        ge=500,
        le=3000,
    )

    as_of: date | None = None


# ==================================================
# Planner Output
# ==================================================


class Section(BaseModel):
    title: str

    target_words: int = Field(
        ge=20,
        le=1000,
    )


class PlannerOutput(BaseModel):
    title: str

    needs_research: bool

    search_queries: list[str]

    sections: list[Section]

    writing_notes: list[str]


# ==================================================
# Search Result
# ==================================================


class SearchResult(BaseModel):
    title: str

    url: str

    snippet: str

    published_at: date | None = None


# ==================================================
# Evidence
# ==================================================


class Evidence(BaseModel):
    sources: list[SearchResult]

    source_count: int

    unique_domains: int

    sufficient: bool

    reason: str

# ==================================================
# Blog Sections
# ==================================================


class BlogSection(BaseModel):
    heading: str

    content: str


# ==================================================
# Writer Output
# ==================================================

class WriterOutput(BaseModel):
    seo_title: str

    meta_description: str

    sections: list[BlogSection]