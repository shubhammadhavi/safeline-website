import pages as PG
from components import band, esc, fill, simple_page
from rendering import render
from schedule import BUILD_GUIDES, php_gate_card, pub_dt
from settings import EXT, SITE


def guide_card(g):
    tag = PG.GUIDE_TAGS.get(g["slug"], "Guide")
    return (
        f'<article class="scard"><div><p class="meta"><span class="gtag">{esc(tag)}</span>{g["minutes"]} min read</p>'
        f'<h3><a href="{g["slug"]}{EXT}">{esc(g["h1"][0].upper() + g["h1"][1:])}</a></h3>'
        f"<p>{esc(g['short'])}</p>"
        f'<p class="scfoot" aria-hidden="true"><span>Read guide →</span>'
        f'<span class="gdate">{esc(g.get("date", PG.UPDATED))}</span></p></div></article>'
    )


def blog_body():
    cards = "".join(php_gate_card(g, guide_card(g)) for g in BUILD_GUIDES)
    return band(
        f'<div class="scards scards-blog">{cards}</div><p style="margin-top:24px;color:var(--mute)">Also useful: our <a href="load-calculator{EXT}" style="color:var(--acc)">load &amp; transformer size calculator</a>.</p>'
    )


DEFAULT_GUIDE_CTA = """<div class="ctabox"><h2>Need help with this?</h2><p>Talk to our engineer about your site – we handle the work and the approvals.</p><a class="btn btn-red" href="#contact" data-svc="Liaisoning – MSEDCL &amp; PWD">Ask our engineer</a></div>"""


def guide_page(g):
    canon = SITE + g["slug"] + ".php"
    d = g.get("date", PG.UPDATED)
    secs = "".join(f"<h2>{esc(h)}</h2>{fill(b)}" for h, b in g["sections"])
    c = g.get("cta")
    ctabox = (
        (
            f'<div class="ctabox"><h2>{esc(c["h2"])}</h2><p>{fill(c["p"])}</p>'
            f'<a class="btn btn-red" href="#contact" data-svc="{c["svc"]}">{esc(c.get("btn", "Ask our engineer"))}</a></div>'
        )
        if c
        else DEFAULT_GUIDE_CTA
    )
    src = "".join(
        f'<li><a href="{esc(url)}" target="_blank" rel="noopener">{esc(t)}</a></li>'
        for t, url in g["sources"]
    )
    body = band(
        render("guide", published=esc(d), minutes=g["minutes"], sections=secs, cta=ctabox, sources=src)
    )
    art = {
        "@type": "Article",
        "headline": g["h1"],
        "description": g["meta"],
        "author": {"@id": SITE + "#business"},
        "publisher": {"@id": SITE + "#business"},
        "dateModified": g.get("modified", pub_dt(g).date().isoformat()),
        "mainEntityOfPage": canon,
        "image": SITE + "img/og-image.jpg",
    }
    return simple_page(
        g["slug"],
        g["title"],
        g["meta"],
        g["h1"][0].upper() + g["h1"][1:],
        g["intro"],
        body,
        crumb=g["h1"][0].upper() + g["h1"][1:].split(":")[0],
        ld_extra=[art],
        mid=("Guides", "blog"),
    )
