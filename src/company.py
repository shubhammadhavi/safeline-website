import re

import pages as PG
from components import (
    LIFT_AFTER,
    LIFT_INTRO,
    LIFT_NAME,
    band,
    client_logos_html,
    esc,
    service_photo,
    u,
)
from rendering import asset, render
from services import GROUPS, S
from settings import EXT, HOME

REG_ROWS = [
    ("Government electrical contractor licence", "MC-11434 (A-Class)"),
    ("P.W.D. registration", "Class “A” (unlimited value of work)"),
    ("MSME certificate", "MH27A0057241"),
    ("Udyam registration", "Micro enterprise"),
    ("NSIC certificate", "NSIC/MUM-AD/GP/RS/S-108MH"),
    ("PF & ESIC", "Registered"),
    ("Bank solvency", "₹1 crore"),
    ("Constitution", "Partnership firm"),
    ("Established", "February 1997"),
]


def reg_table():
    return (
        "<table>" + "".join(f"<tr><th>{esc(a)}</th><td>{esc(b)}</td></tr>" for a, b in REG_ROWS) + "</table>"
    )


def about_body():
    return band(render("about", ext=EXT, registration=reg_table())) + band(
        render("about-contact", ext=EXT), soft=True
    )


def contact_body():
    return band("""<div class="g3">
 <div class="card2"><h2 style="font-size:20px">Call us</h2><p><a href="tel:+919372156520">+91 93721 56520</a><br><a href="tel:+918104861607">+91 81048 61607</a></p></div>
 <div class="card2"><h2 style="font-size:20px">WhatsApp</h2><p><a class="wa" href="https://wa.me/919372156520" target="_blank" rel="noopener">Message +91 93721 56520</a><br><span class="meta">Send your BOQ or drawings here</span></p></div>
 <div class="card2"><h2 style="font-size:20px">Email</h2><p><a href="mailto:safelineelectricals@gmail.com">safelineelectricals@gmail.com</a></p></div>
</div>
<div class="card2" style="margin-top:18px"><h2 style="font-size:20px">Office</h2>
 <p>Plot No. ISP-10, above Hotel Jaimatadi, opposite Aditya Birla Company, MIDC Taloja Industrial Area, Navi Mumbai 410208, Maharashtra</p>
 <p><a class="btn btn-line" style="color:var(--acc)" href="https://www.google.com/maps?q=19.0558691,73.1055177" target="_blank" rel="noopener">Open in Google Maps</a></p></div>""")


def clients_body():
    g = "".join(f"<li>{esc(n)}{f' <small>– {esc(w)}</small>' if w else ''}</li>" for n, w in PG.GOV)
    p = "".join(f"<li>{esc(n)}{f' <small>– {esc(w)}</small>' if w else ''}</li>" for n, w in PG.PVT)
    return band(f"""<div class="cl" style="margin-top:0"><div><h2 style="font-size:24px">Government &amp; PSU</h2><ul class="chips">{g}</ul></div>
<div><h2 style="font-size:24px">Industry</h2><ul class="chips">{p}</ul></div></div>
{client_logos_html()}
<p style="margin-top:28px;color:var(--mute)">Work for these organisations has included substations, HT/LT cabling, panels, earthing, lighting, liaisoning and maintenance across <a href="electrical-contractor-in-mumbai{EXT}" style="color:var(--acc)">Mumbai</a>, Navi Mumbai, Thane and Raigad.</p>
<p id="contact" style="display:flex;flex-wrap:wrap;gap:12px;margin-top:20px;scroll-margin-top:100px"><a class="btn btn-red" href="contact{EXT}?request=clients#contact">Discuss working with Safeline</a><a class="btn btn-line" style="color:var(--acc)" href="statuary{EXT}">Statutory details</a></p>""")


def statutory_body():
    return band(f"""<div class="ab"><div>{reg_table()}</div>
<div class="prose"><h2 style="margin-top:0">Certificates and documents</h2>
<p>Copies of our electrical contractor licence, registrations and other statutory documents are available for vendor registration and tender submissions.</p>
<p id="contact" style="scroll-margin-top:100px"><a class="btn btn-red" href="contact{EXT}?request=documents#contact">Request documents</a></p>
<p class="meta">See also <a href="tools{EXT}">tools &amp; plant</a> and <a href="profile{EXT}">about us</a>.</p></div></div>""")


def tools_body():
    rows = "".join(
        f'<tr><td>{i}</td><td>{esc(n)}</td><td style="text-align:right">{q}</td><td>{esc(un)}</td></tr>'
        for i, (n, q, un) in enumerate(PG.TOOLS, 1)
    )
    return band(f"""<div class="ab"><div class="scroll"><table class="stack"><thead><tr><th>Sr.</th><th>Tool / equipment</th><th style="text-align:right">Qty</th><th>Unit</th></tr></thead>{rows}</table></div>
<div class="prose"><h2 style="margin-top:0">Testing instruments</h2>
<p>Our teams carry their own testing equipment, including 5 meggers (insulation testers), 3 earth testers, 7 multimeters, 10 tong testers and 5 continuity testers – used for testing and commissioning, <a href="{u("earthing-system-installation-navi-mumbai")}">earthing tests</a> and <a href="{u("amc-electrical-contractors-navi-mumbai")}">AMC</a> visits.</p>
<h2>Access equipment</h2><p>For work at height, we have a 13 m truck-mounted boom lift with an operator.</p>
<p id="contact" style="display:flex;flex-wrap:wrap;gap:12px;scroll-margin-top:100px"><a class="btn btn-red" href="contact{EXT}?request=tools#contact">Ask about site equipment</a><a class="btn btn-line" style="color:var(--acc)" href="statuary{EXT}">View licences and registrations</a></p></div></div>""")


PRODUCT_CSS = asset("product.css")


def product_body():
    lighting, ht, power, poles = (items for _, items in PG.PRODUCTS)
    categories = [
        (
            "street",
            "Street lighting",
            "LED street light fixtures",
            "products/led-streetlight.jpg",
            lighting[:1],
        ),
        ("mast", "High-mast lighting", "Masts and floodlights", "photos/high-mast.webp", lighting[-1:]),
        (
            "industrial",
            "Industrial lighting",
            "High bay and flameproof fittings",
            "photos/stock/high-mast-lamp.jpg",
            lighting[1:-1],
        ),
        (
            "switchgear",
            "HT switchgear",
            "Ring main units and protection",
            "photos/stock/electrical-switchgear-bay.jpg",
            ht,
        ),
        (
            "distribution",
            "Power distribution",
            "Distribution equipment",
            "photos/stock/outdoor-transformer-unit.jpg",
            power,
        ),
        ("poles", "Poles & earthing", "Steel structures and earthing", "photos/light-pole.webp", poles),
    ]
    cards, details = [], []
    for key, title, subtitle, photo, items in categories:
        cards.append(f"""<a class="product-link" href="#{key}">
<span><strong>{esc(title)}</strong>{esc(subtitle)}
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12h18m-8-8 8 8-8 8"/></svg></span>
<img src="img/{photo}" alt=""></a>""")
        links = [f'<a href="{u(sl)}">{esc(n)}</a>' if sl else esc(n) for n, sl in items]
        li = "".join(f"<li>{link}</li>" for link in links)
        details.append(
            f'<section class="product-info" id="{key}" tabindex="-1"><h2>{esc(title)}</h2><ul class="plist">{li}</ul></section>'
        )
    featured = [
        ("img/products/dg-set.jpg", "Silent diesel generator (DG) sets"),
        ("img/products/armoured-power-cables.jpg", "HT & LT armoured power cables up to 33 kV"),
        ("img/products/cable-tray.jpg", "Perforated & ladder GI cable trays"),
        ("img/photos/stock/electrical-switchgear-bay.jpg", "22/11 kV switchgear & RMU bays"),
        ("img/photos/stock/hv-switchgear-yard.jpg", "Outdoor substation switchgear & isolators"),
        ("img/photos/stock/transformer-yard.webp", "Step-down power transformers"),
        ("img/photos/stock/electrical-panel.jpg", "LT distribution & APFC panels"),
        ("img/photos/stock/overhead-line-worker.jpg", "RSJ poles & overhead line hardware"),
    ]
    gal = "".join(
        f'<li><figure><img src="{im}" alt="{esc(c)}" width="800" height="500" loading="lazy" decoding="async"><figcaption>{esc(c)}</figcaption></figure></li>'
        for im, c in featured
    )
    return render("products", cards="".join(cards), details="".join(details), gallery=gal)


PRIVACY = render("privacy", updated=PG.UPDATED)
NOTFOUND = render("404", home=HOME, ext=EXT)


def service_visual(slug):
    photo, caption = service_photo(slug)
    if photo:
        return f'<img src="{photo}" alt="{caption}" width="400" height="250" loading="lazy" decoding="async">'
    return (
        f'<img src="img/services/{slug}.svg" alt="" width="400" height="250" loading="lazy" decoding="async">'
    )


def services_body():
    ids = {g: re.sub(r"[^a-z]+", "-", g.lower()).strip("-") for g in GROUPS}
    jump = (
        '<nav class="sjump" aria-label="Service categories">'
        + "".join(f'<a href="#{ids[g]}">{esc(g)}</a>' for g in GROUPS)
        + "</nav>"
    )
    out = []
    for g in GROUPS:
        cards = "".join(
            f'<article class="scard">{service_visual(x["slug"])}'
            f'<div><h3><a href="{u(x["slug"])}">{esc(x["name"])}</a></h3><p>{esc(x["intro"])}</p><span aria-hidden="true">View details →</span></div></article>'
            + (
                f'<article class="scard"><img src="img/photos/stock/boom-lift-lighting-service.jpg" alt="Truck-mounted boom lift with a worker in the basket servicing a street light" width="400" height="250" loading="lazy" decoding="async">'
                f'<div><h3><a href="rent-boom-lift{EXT}">{esc(LIFT_NAME)}</a></h3><p>{esc(LIFT_INTRO)}</p><span aria-hidden="true">Get your price →</span></div></article>'
                if x["slug"] == LIFT_AFTER
                else ""
            )
            for x in S
            if x["group"] == g
        )
        out.append(
            f'<section class="sgroup" id="{ids[g]}" aria-labelledby="{ids[g]}-h"><h2 id="{ids[g]}-h">{esc(g)}</h2><div class="scards">{cards}</div></section>'
        )
    return f'<section class="band"><div class="wrap">{jump}{"".join(out)}<p style="margin-top:32px;font-size:17px">Need materials only? <a href="product{EXT}" style="color:var(--acc);font-weight:600">See the products we supply →</a></p></div></section>'
