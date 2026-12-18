import re
from datetime import date, datetime
from pathlib import Path

import markdown
import yaml
from pydantic import BaseModel, ConfigDict, Field


class Page(BaseModel):
    model_config = ConfigDict(str_min_length=1, extra="forbid")
    slug: str = Field(pattern=r"^[a-zA-Z0-9-]+$")
    h1: str
    title: str
    meta: str
    intro: str


class Service(Page):
    model_config = ConfigDict(extra="allow")
    name: str
    group: str
    sections: list = Field(min_length=1)
    faq: list


class CTA(BaseModel):
    h2: str
    p: str
    svc: str
    btn: str = "Ask our engineer"


class Guide(Page):
    minutes: int = Field(gt=0)
    short: str
    sources: list[tuple[str, str]]
    sections: list[tuple[str, str]] = Field(min_length=1)
    publish_at: str | None = None
    publish_date: str | None = None
    date: str | None = None
    modified: str | None = None
    cta: CTA | None = None
    tag: str = "Guide"
    order: int = 100000


def read_guide(path: Path) -> Guide:
    prefix, meta, body = path.read_text().split("---\n", 2)
    if prefix:
        raise ValueError(path)
    data = yaml.safe_load(meta)
    parts = re.split(r"^## (.+)\n", body, flags=re.M)
    if parts[0].strip():
        raise ValueError(f"Expected ## heading in {path}")
    sections = []
    for h, b in zip(parts[1::2], parts[2::2]):
        b = b.removeprefix("\n").removesuffix("\n\n" if len(sections) + 1 < len(parts) // 2 else "\n")
        sections.append((h, b if b.startswith("<") else markdown.markdown(b, extensions=["tables"])))
    g = Guide(**data, sections=sections)
    if g.slug != path.stem:
        raise ValueError(path)
    if g.modified:
        date.fromisoformat(g.modified)
    if g.publish_at and g.publish_date:
        raise ValueError(f"Choose one publication time in {path}")
    if g.publish_at:
        datetime.strptime(g.publish_at, "%Y-%m-%d %H:%M")
    if g.publish_date:
        date.fromisoformat(g.publish_date)
    return g


def load_guides():
    records = sorted(
        map(read_guide, sorted(Path(__file__).with_name("guides").glob("*.md"))), key=lambda g: g.order
    )
    tags = {g.slug: g.tag for g in records}
    if len(tags) != len(records):
        raise ValueError("Duplicate guide slug")
    return [g.model_dump(exclude_none=True, exclude={"tag", "order"}) for g in records], tags
