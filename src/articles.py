import json
from html import unescape
from urllib.parse import quote_plus

import pages as PG
from components import OPTS, band, esc, fill, simple_page
from guide_photos import guide_photo
from rendering import asset, render
from schedule import BUILD_GUIDES, php_gate_card, pub_dt
from settings import EXT, SITE


def guide_card(g):
    photo, _ = guide_photo(g)
    tag = PG.GUIDE_TAGS.get(g["slug"], "Guide")
    return (
        f'<article class="scard"><img class="guide-thumb" src="{photo}" alt="" '
        f'width="800" height="450" loading="lazy" decoding="async"><div><p class="meta"><span class="gtag">{esc(tag)}</span>{g["minutes"]} min read</p>'
        f'<h3><a href="{g["slug"]}{EXT}">{esc(g["h1"][0].upper() + g["h1"][1:])}</a></h3>'
        f"<p>{esc(g['short'])}</p>"
        f'<p class="scfoot" aria-hidden="true"><span>Read guide →</span>'
        f'<span class="gdate">{esc(g.get("date", PG.UPDATED))}</span></p></div></article>'
    )


def contact_script():
    # Only expose the titles of guides that can be read at request time.
    entries = []
    for g in BUILD_GUIDES:
        title = g["h1"][:1].upper() + g["h1"][1:]
        service = unescape((g.get("cta") or {}).get("svc", ""))
        entry = json.dumps([g["slug"], [title, service]], ensure_ascii=False).replace("<", r"\u003c")
        entries.append(php_gate_card(g, entry + ","))
    return (
        "<script>"
        + asset("contact-request.js").replace("__GUIDES__", "[" + "".join(entries) + "]")
        + "</script>"
    )


def blog_body():
    cards = "".join(php_gate_card(g, guide_card(g)) for g in BUILD_GUIDES)
    return band(
        f'<div class="scards scards-blog">{cards}</div><p id="contact" style="margin-top:24px;scroll-margin-top:100px"><a class="btn btn-line" style="color:var(--acc)" href="contact{EXT}#contact">Ask an engineer about your project</a></p>'
    )


def guide_page(g):
    photo, alt = guide_photo(g)
    canon = SITE + g["slug"] + ".php"
    d = g.get("date", PG.UPDATED)
    secs = "".join(f"<h2>{esc(h)}</h2>{fill(b)}" for h, b in g["sections"])
    c = g.get("cta")
    if c:
        service = unescape(c["svc"])
        if service not in OPTS:
            raise ValueError(f"Unknown service for {g['slug']}: {service}")
        href = f"contact{EXT}?service={quote_plus(service)}&amp;guide={g['slug']}#contact"
        secs = secs.replace("{guide_enquiry}", href)
        ctabox = (
            f'<div class="ctabox" id="contact" style="scroll-margin-top:100px"><h2>{esc(c["h2"])}</h2><p>{fill(c["p"])}</p>'
            f'<a class="btn btn-red" href="{href}">{esc(c["btn"])}</a>'
            '<p class="meta" style="margin-top:12px">Use the form for your enquiry. Send files separately by email or WhatsApp.</p></div>'
        )
    else:
        ctabox = (
            f'<p id="contact"><a class="btn btn-red" href="contact{EXT}#contact">Ask our engineer</a></p>'
        )
    src = "".join(
        f'<li><a href="{esc(url)}" target="_blank" rel="noopener">{esc(t)}</a></li>'
        for t, url in g["sources"]
    )
    body = band(
        render("guide", photo=photo, alt=esc(alt), published=esc(d), minutes=g["minutes"], sections=secs, cta=ctabox, sources=src)
    )
    art = {
        "@type": "Article",
        "headline": g["h1"],
        "description": g["meta"],
        "author": {"@id": SITE + "#business"},
        "publisher": {"@id": SITE + "#business"},
        "dateModified": g.get("modified", pub_dt(g).date().isoformat()),
        "mainEntityOfPage": canon,
        "image": SITE + photo,
    }
    return simple_page(
        g["slug"],
        g["title"],
        g["meta"],
        g["h1"][0].upper() + g["h1"][1:],
        g["intro"],
        body,
        contact=False,
        crumb=g["h1"][0].upper() + g["h1"][1:].split(":")[0],
        ld_extra=[art],
        mid=("Guides", "blog"),
    )
