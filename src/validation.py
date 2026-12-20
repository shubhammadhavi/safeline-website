"""Check generated pages against the public PHP URL contract."""

import json
import re
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

from settings import SITE


def unique(slugs: list[str]) -> None:
    if len(slugs) != len(set(slugs)):
        raise ValueError("Duplicate output slug")


def validate(
    folder: Path, today: date, hidden: set[str], future: set[str], redirects: dict[str, str]
) -> None:
    errors = []
    pages = {}
    for file in folder.glob("*.php"):
        html = file.read_text()
        if file.name in {"quota.php", "send.php", "notify-deploy.php", "lift-quote.php", "sitemap.php"}:
            continue
        name = file.name
        pages[name] = html
        url = SITE + ("" if name == "index.php" else name)
        for pattern in (
            r"<title>[^<]+</title>",
            r'<meta name="description" content="[^"]+">',
            r'<link rel="canonical" href="' + re.escape(url) + '">',
            r'<meta name="robots" content="' + ("noindex" if name in hidden else "index") + ', follow">',
        ):
            if len(re.findall(pattern, html)) != 1:
                errors.append(f"{name}: {pattern}")
        scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        if not scripts:
            errors.append(f"{name}: missing schema")
        for script in scripts:
            schema = json.loads(script)
            if schema["@context"] != "https://schema.org" or not schema["@graph"]:
                errors.append(name)
            for item in schema["@graph"]:
                if not item.get("@type"):
                    errors.append(name)
                for key in ("dateModified", "datePosted", "validThrough"):
                    if key in item:
                        date.fromisoformat(item[key][:10])
        for link in re.findall(r'\s(?:href|src|action)="([^"]+)"', html):
            dest = urlsplit(link)
            if dest.scheme or dest.netloc:
                if not link.startswith(SITE):
                    continue
            target = dest.path.lstrip("/")
            if target and (".." in target.split("/") or not (folder / target).is_file()):
                errors.append(f"{name}: {link}")
        if "{u:" in html:
            errors.append(f"{name}: unresolved internal link")
    rules = (folder / ".htaccess").read_text()
    for old, new in redirects.items():
        if (
            new
            and new not in pages
            or old in pages
            or f"RewriteRule ^{re.escape(old)}$ {SITE}{new} [R=301,L]" not in rules
        ):
            errors.append(f"{old} -> {new}")
    listed = set()
    for row in ET.parse(folder / "sitemap.xml").getroot():
        loc = row[0].text or ""
        name = loc.removeprefix(SITE) or "index.php"
        if not loc.startswith(SITE) or name in listed or date.fromisoformat(row[1].text or "") > today:
            errors.append(loc)
        listed.add(name)
    if listed != pages.keys() - hidden - future:
        errors.extend(listed.symmetric_difference(pages.keys() - hidden - future))
    if errors:
        raise ValueError(sorted(set(errors))[:20])
