"""Shared modification dates for the static and time-gated sitemaps."""
import hashlib
import json
from pathlib import Path
import re

STATE = Path(__file__).with_name("sitemap-dates.json")


def fingerprint(path):
    page = path.read_text(encoding="utf-8")
    main = re.search(r"<main\b[^>]*>(.*?)</main>", page, re.S).group(1)
    # Shared enquiry form and automatic guide feeds have their own lifecycle.
    if path.name != "contact.php":
        main = re.sub(r'<section [^>]*id="contact".*?</section>', '', main, flags=re.S)
    if path.name in ("index.php", "blog.php"):
        main = re.sub(r'<article class="scard">.*?</article>', '', main, flags=re.S)
    main = re.sub(r'<\?php.*?\?>|<(script|style)\b.*?</\1>', '', main, flags=re.S)
    head = re.findall(r'<title>.*?</title>|<meta name="description"[^>]*>', page, re.S)
    # Keep meaningful link/image changes but ignore layout, classes and whitespace.
    content = re.sub(r'<[^>]+>', lambda m: ' ' + ' '.join(
        re.findall(r'(?:href|src|alt)="([^"]*)"', m[0])) + ' ', main)
    return hashlib.sha256(' '.join((' '.join(head) + content).split()).encode()).hexdigest()


def write(out, site, urls, guides, now):
    out = Path(out)
    state = json.loads(STATE.read_text())
    today = now.date().isoformat()
    header = '<?xml version="1.0" encoding="UTF-8"?>'
    xml = [header]
    php = [f'''<?php header("Content-Type: application/xml; charset=UTF-8"); echo '{header}' . "\\n"; ?>''']
    root = '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    xml.append(root)
    php.append(root)
    live = max((dt.date().isoformat() for dt in guides.values() if dt <= now), default='')
    future = sorted(set(dt for dt in guides.values() if dt > now))
    # Only the first publication each day can advance a date-only value.
    releases = {}
    for dt in future:
        releases.setdefault(dt.date().isoformat(), int(dt.timestamp()))
    for url in dict.fromkeys([*urls, *guides]):
        name = url[len(site):] or 'index.php'
        digest = fingerprint(out / name)
        pub = guides.get(url)
        start = pub.date().isoformat() if pub else today
        old, modified = state.get(name, (digest, start))
        if old != digest:
            modified = today
        if pub:
            modified = max(modified, start)
        state[name] = [digest, modified]

        listing = name in ('index.php', 'blog.php')
        if listing:
            modified = max(modified, live)
        row = f'  <url><loc>{url}</loc><lastmod>{modified}</lastmod></url>'
        if pub and pub > now:
            php.append(f'<?php if (time() >= {int(pub.timestamp())}) {{ ?>{row}\n<?php }} ?>')
            continue
        xml.append(row)
        if listing and future:
            # The visible cards change at publication even without another build.
            code = f"<?php $lm = '{modified}';"
            for day, timestamp in releases.items():
                if day > modified:
                    code += f"\nif (time() >= {timestamp}) $lm = '{day}';"
            row = row.replace(modified, code + " echo $lm; ?>")
        php.append(row)
    for ext, lines in [('xml', xml), ('php', php)]:
        (out / ('sitemap.' + ext)).write_text('\n'.join(lines + ['</urlset>', '']))
    STATE.write_text(json.dumps(state, sort_keys=True, indent=2) + '\n')
