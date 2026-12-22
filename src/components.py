import html
import json
import re

import calcs as CL
import settings
from rendering import asset, render
from seo import BIZ, head
from services import GROUPS, S
from settings import EXT, HOME, MODE, SITE

BY = {s["slug"]: s for s in S}

PHOTO = {
    "amc-electrical-contractors-navi-mumbai": "stock/switchgear",
    "electrical-substation-installation-navi-mumbai": "stock/substation-yard",
    "liasoning-work-MSEDCL-PWD-navi-mumbai": "stock/engineers-drawings",
    "msedcl-load-sanction-navi-mumbai": "stock/transformer-yard",
    "electrical-inspector-approval-navi-mumbai": "stock/site-survey",
    "transformer-installation-navi-mumbai": "stock/transformer-yard",
    "lt-panels-supplying-navi-mumbai": "stock/switchgear",
    "cable-tray-laying-installation-in-navi-mumbai": "cable-tray",
    "street-light-pole-light-installation-navi-mumbai": "light-pole",
    "truck-mounted-boom-lift-rental-service-for-industrial": "boom-lift",
    "high-mast-lighting": "high-mast",
    "dg-set": "dg-set",
    "overhead-line-works": "linemen",
    "ev-charger-installation-navi-mumbai": "stock/ev-charger-station.jpg",
}
# Captions under the service-page photos: say what each photo actually shows (stock photos,
# so no claim that they are Safeline projects). Keyed by the PHOTO value.
PHOTO_CAP = {
    "stock/switchgear": "LT switchgear panels with air circuit breakers in an electrical room",
    "stock/substation-yard": "Outdoor substation with a power transformer, HT bushings and steel gantry",
    "stock/engineers-drawings": "Engineers reviewing drawings at a construction site",
    "stock/transformer-yard": "Oil-filled power transformer with radiators at a substation",
    "stock/site-survey": "Surveyor using a total station on a project site",
    "cable-tray": "Cable trays run along a ceiling alongside service pipes",
    "light-pole": "Tall lighting pole with a ring of LED floodlights",
    "boom-lift": "Workers at height on a boom lift platform",
    "high-mast": "High mast lighting tower with a ring of floodlights",
    "dg-set": "Diesel generator set with its outdoor distribution panel",
    "linemen": "Linemen working on an overhead line pole with a pole-mounted transformer",
    "stock/ev-charger-station.jpg": "Public EV fast-charging station with cars charging",
}
GPHOTO = {
    "Substations & HT": "stock/substation-yard",
    "LT & building services": "stock/switchgear",
    "Maintenance & approvals": "stock/engineers-drawings",
    "Lighting & equipment": "high-mast",
}


def service_photo(slug):
    if slug == "ht-lt-cable-upto-33kv":
        return "img/products/armoured-power-cables.jpg", "Armoured power cables"
    photo = PHOTO.get(slug)
    if not photo:
        return None, ""
    return "img/photos/" + photo + ("" if "." in photo else ".webp"), esc(PHOTO_CAP[photo])


def u(slug):
    return slug + EXT


def fill(txt):
    return re.sub(r"\{u:([^}]+)\}", lambda m: u(m.group(1)), txt).replace("{x}", EXT)


esc = html.escape

MBAR = render("mbar")
OPTS = [s["name"] for s in S] + [
    "Power factor correction (APFC)",
    "Product supply",
    "Company profile / vendor registration documents",
    "Other",
]
SELECT = '<option value="">Select a service</option>' + "".join(f"<option>{esc(o)}</option>" for o in OPTS)
footer_sv = "".join(
    f'<li><a href="{u(s["slug"])}">{esc(s["name"])}</a></li>'
    + (
        f'<li><a href="rent-boom-lift{EXT}">Rent a Boom Lift</a></li>'
        if s["slug"] == "truck-mounted-boom-lift-rental-service-for-industrial"
        else ""
    )
    for s in S
)
FOOTER = render("footer", services=footer_sv, ext=EXT)
_SCRIPT = (
    "<script>"
    + asset("enquiry.js")
    + asset("site.js")
    .replace("__DEPLOY__", "true" if MODE == "deploy" else "false")
    .replace(
        "__LEAD__",
        json.dumps(
            settings.ADS_CONVERSION if MODE == "deploy" and settings.ADS_CONVERSION_MODE == "leads" else ""
        ),
    )
    + "</script>"
)
SCRIPT = _SCRIPT.replace("/*PRODUCT_MODULE*/", "")
PRODUCT_SCRIPT = _SCRIPT.replace("/*PRODUCT_MODULE*/", asset("product.js"))
TURNSTILE = (
    f'<div id="ts-box" data-sitekey="{html.escape(settings.TURNSTILE_SITE_KEY)}"></div>'
    if (settings.TURNSTILE_SITE_KEY and MODE == "deploy")
    else '<div id="ts-box" data-sitekey=""></div>'
)


def enquiry_form(dedicated=False, products=False):
    return render(
        "contact",
        timelines=("Immediately", "Within 1 month", "1–3 months", *CL.HTLT_TIMELINES),
        products=products, options=SELECT, captcha=TURNSTILE, ext=EXT, deploy=MODE == "deploy", dedicated=dedicated
    )


CONTACT = enquiry_form()
# The Rent a Boom Lift landing page (boomlift.py) is listed among the services, right after
# the Boom Lift Rental service page, in the Services menu, the footer and the services page.
LIFT_AFTER = "truck-mounted-boom-lift-rental-service-for-industrial"
LIFT_NAME = "Rent a Boom Lift – Instant Price"
LIFT_INTRO = "Boom lift, hydraulic ladder or sky lift on rent with operator. Pick the work, height, area and days to see your price in under a minute."


def lift_li(x):
    return f'<li><a href="rent-boom-lift{EXT}">{esc(LIFT_NAME)}</a></li>' if x["slug"] == LIFT_AFTER else ""


def services_menu():
    cols = "".join(
        f'<div><p class="ddh">{esc(g)}</p><ul>'
        + "".join(
            f'<li><a href="{u(x["slug"])}">{esc(x["name"])}</a></li>' + lift_li(x)
            for x in S
            if x["group"] == g
        )
        + "</ul></div>"
        for g in GROUPS
    )
    return (
        f'<div class="dd"><button type="button" class="ddb" id="ddb" aria-expanded="false" aria-controls="ddp">Services'
        f'<svg class="chev" viewBox="0 0 24 24" width="16" height="16"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2"/></svg></button>'
        f'<div class="ddp" id="ddp" hidden><div class="ddg">{cols}</div><a class="ddall" href="services{EXT}">View all services →</a></div></div>'
    )


def tophead(home):
    return render("header", menu=services_menu(), ext=EXT, logo="#top" if home else HOME)


def faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)


def faq_ld(faq):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq
        ],
    }


CHECK = '<svg class="i"><use href="#i-check"/></svg>'
AREAS = """<ul class="areas">
<li><b>Navi Mumbai</b>Taloja MIDC, Turbhe, Vashi, Kalamboli, Dronagiri</li>
<li><b>Raigad</b>Panvel, Patalganga, Khopoli, Roha, Mahad, Alibaug</li>
<li><b>Thane</b>Wagle Estate, Bhiwandi, Dombivli, Ambarnath</li>
<li><b>Mumbai</b>Andheri MIDC, Wadala, Chembur &amp; Greater Mumbai</li></ul>
<p class="meta" style="margin-top:12px"><b>Across Maharashtra (large &amp; turnkey projects):</b> Pune, Nashik, Chhatrapati Sambhajinagar, Nagpur, Kolhapur and other MIDC hubs — plus outstation projects depending on scope (<a href="electrical-contractor-in-maharashtra.php" style="color:var(--acc)">details</a>).</p>"""

CLIENT_LOGOS = [
    ("1.webp", "Hikal"),
    ("2.webp", "IDBI Bank"),
    ("3.webp", "Indian Institute of Geomagnetism"),
    ("4.webp", "MJ Biopharm Pvt. Ltd."),
    ("5.webp", "MIDC"),
    ("6.webp", "United Van Der Horst Ltd."),
    ("7.webp", "Asian Paints"),
    ("8.webp", "Shirke"),
    ("9.webp", "Bhushan Steel"),
    ("10.webp", "Central Warehousing Corporation"),
    ("11.webp", "Deepak Fertilisers and Petrochemicals"),
    ("12.webp", "Exide Industries"),
    ("13.webp", "Indian Oil Corporation Ltd."),
    ("23.jpg", "Mahanagar Gas Ltd. (MGL)"),
    ("14.webp", "Infocity"),
    ("15.webp", "Kala Jyothi"),
    ("16.webp", "Lubrizol India"),
    ("17.webp", "Maharashtra State Warehousing Corporation"),
    ("18.webp", "Namco Industries"),
    ("19.webp", "Powerika"),
    ("20.webp", "Rohm and Haas India"),
    ("21.webp", "Steel Authority of India Ltd."),
    ("22.webp", "Tatsuno India"),
]


def client_logos_html():
    return (
        '<ul class="cl-logos">'
        + "".join(
            f'<li><img src="img/clients/{f}" alt="{esc(n)} - Safeline Electricals client" width="160" height="98" loading="lazy" decoding="async"></li>'
            for f, n in CLIENT_LOGOS
        )
        + "</ul>"
    )


def tool_card(slug):
    t = CL.TOOL_CARDS.get(slug)
    if not t:
        return ""
    return (
        f'<div class="card"><p class="meta" style="margin:0 0 4px">Free tool</p><h3>{esc(t[1])}</h3>'
        f'<p style="color:var(--mute);font-size:15px;margin:0">{esc(t[2])}</p>'
        f'<a class="btn btn-line" href="{t[0]}{EXT}">Open the calculator</a></div>'
    )


LIFT_CTA = (
    f'<p class="liftcta"><a href="rent-boom-lift{EXT}"><b>Get an instant boom lift price</b>'
    f"<span>Pick the work, height, area and days – see your rent in under a minute →</span></a></p>"
)


def simple_page(
    slug,
    title,
    meta,
    h1,
    intro,
    body,
    extra_js="",
    contact=True,
    crumb="",
    ld_extra=None,
    noindex=False,
    mid=None,
):
    canon = SITE + slug + ".php"
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE}]
    if mid:
        items.append({"@type": "ListItem", "position": 2, "name": mid[0], "item": SITE + mid[1] + ".php"})
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": crumb or h1, "item": canon})
    ld = [BIZ, {"@type": "BreadcrumbList", "itemListElement": items}] + (ld_extra or [])
    hero = (
        ""
        if slug in ("product", "contact")
        else f"""<section class="phero"><div class="wrap" style="grid-template-columns:minmax(0,1fr)">
 <div><p class="crumb"><a href="{HOME}">Home</a> › {(f'<a href="{mid[1]}{EXT}">{esc(mid[0])}</a> › ') if mid else ""}{esc(crumb or h1)}</p><h1>{esc(h1)}</h1><p>{esc(intro)}</p></div>
</div></section>
"""
    )
    page = render(
        "layout",
        head=head(title, meta, canon, ld, noindex),
        header=tophead(False),
        hero=hero,
        body=body,
        contact=enquiry_form(dedicated=slug == "contact", products=slug == "product")
        if slug in ("contact", "product") else CONTACT if contact else "",
        footer=FOOTER,
        bar=MBAR,
        script=PRODUCT_SCRIPT if slug == "product" else SCRIPT,
        extra=extra_js,
    )
    if contact:
        return page
    destination = (
        f"contact{EXT}#contact"
        if slug in {"clients", "tools", "statuary", "blog", "calculators", "profile"}
        or slug.startswith("guide-")
        else f"{HOME}#contact"
    )
    return page.replace('href="#contact"', f'href="{destination}"')


def band(inner, soft=False):
    return f'<section class="band"{' style="background:var(--soft)"' if soft else ""}><div class="wrap">{inner}</div></section>'


NAMES = {
    "n": "name",
    "c": "company",
    "p": "phone",
    "e": "email",
    "s": "service",
    "l": "site",
    "k": "load",
    "t": "timeline",
    "h": "source",
    "m": "message",
}


def polish(h):
    h = h.replace("light-dark(#173d1e,#9bd59b)", "var(--acc)").replace(
        "light-dark(var(--g),#9bd59b)", "var(--acc)"
    )
    h = h.replace("--acc:var(--acc)", "--acc:light-dark(#173d1e,#9bd59b)")
    h = re.sub(r'<svg(?![^>]*aria-hidden)(?![^>]*role="img")', '<svg aria-hidden="true" focusable="false"', h)
    h = re.sub(r"<thead>.*?</thead>", lambda m: m.group(0).replace("<th>", '<th scope="col">'), h, flags=re.S)
    h = h.replace("<th>", '<th scope="row">')
    for i, n in NAMES.items():
        h = h.replace(f'id="{i}"', f'id="{i}" name="{n}"', 1) if f'for="{i}"' in h or "<label>" in h else h
    h = re.sub(
        r'<label>((?:(?!</label>).)*?)<(input|select|textarea) id="(\w+)"',
        r'<label for="\3">\1<\2 id="\3"',
        h,
        flags=re.S,
    )
    for i in ("n", "p", "s"):
        h = h.replace(f'id="{i}"', f'id="{i}" aria-required="true"', 1) if f'for="{i}"' in h else h
    return h
