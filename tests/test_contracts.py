import json
from datetime import date
from pathlib import Path

import pytest
from parity import GOLD, ROOT, build, copy_reference_inputs
from pydantic import ValidationError

from content import load_guides, read_guide
from settings import Settings
from validation import unique, validate


def test_output(tmp_path):
    copy_reference_inputs(tmp_path / "src")
    assert build(tmp_path) == json.loads(GOLD.read_text())


def test_invalid(tmp_path):
    with pytest.raises(ValidationError):
        Settings.model_validate({"mode": "release", "now": "2026-12-18"})
    with pytest.raises(ValueError):
        unique(["index", "index"])
    records, _ = load_guides()
    assert len(records) >= 72
    guide = next((ROOT / "src/guides").glob("*.md"))
    target = tmp_path / guide.name
    target.write_text(guide.read_text().replace("minutes: ", "minutes: -"))
    with pytest.raises(ValidationError):
        read_guide(target)


def test_markdown(tmp_path):
    path = tmp_path / "guide-demo.md"
    path.write_text("""---
slug: guide-demo
publish_at: '2027-01-12 09:30'
title: Test
h1: Heading
meta: Summary
intro: Introduction
short: Card
minutes: 2
sources: []
---
## A section

See [our services]({u:services}).
""")
    guide = read_guide(path)
    assert guide.sections == [("A section", '<p>See <a href="{u:services}">our services</a>.</p>')]
    path.write_text(path.read_text().replace("01-12", "02-31"))
    with pytest.raises(ValueError):
        read_guide(path)


def test_bad_link_and_future_date(tmp_path: Path):
    (tmp_path / "index.php").write_text('<a href="missing.php">Oops</a>')
    (tmp_path / ".htaccess").touch()
    (tmp_path / "sitemap.xml").write_text(
        "<urlset><url><loc>https://safelineelectricals.com/</loc><lastmod>2030-01-01</lastmod></url></urlset>"
    )
    with pytest.raises(ValueError, match="missing.php") as exc:
        validate(tmp_path, date(2026, 12, 18), set(), set(), {})
    assert "https://safelineelectricals.com/" in str(exc.value)
