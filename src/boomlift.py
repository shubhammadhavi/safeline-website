from rendering import asset, render

r"""Rent a Boom Lift – a self-contained landing section for Google Ads, built by build.py.

Pages (flat URLs like the rest of the site):
  rent-boom-lift            main landing page; the H1 swaps to the searcher's own word (see KW_MAP)
  hydraulic-ladder-on-rent  \
  sky-lift-on-rent           \  the same machine under the names people actually search for
  cherry-picker-on-rent      /
  man-lift-on-rent          /
Quote requests POST to lift-quote.php (emails the office) and can also go out on WhatsApp.

This file has its own styles, header and footer. It does not change any other Safeline page.
To change the rate, the fleet or the areas, edit the settings below and rebuild."""
import html
import json
import os
import shutil

esc = html.escape
SITE = "https://safelineelectricals.com/"
PHONE = "+919372156520"
PHONE_TXT = "+91 93721 56520"
WA = "919372156520"

# ---- Settings -------------------------------------------------------------
RATE = 10000  # ₹ per day (8-hour shift, operator included) inside the Navi Mumbai zone
MAX_H = 13  # working height of the machine we have today, metres
# Google Ads conversion fired on a lead (mail accepted) on these pages only.
# Leave "" to use the site's ADS_CONVERSION from settings.py. Best: create a separate
# "Boom lift lead" conversion action in Google Ads and paste its send_to value here.
LIFT_ADS_CONVERSION = ""

# Area options in the quote form: (group, [(label, zone)]). Zone "nm" = flat ₹10,000/day;
# "far" = ₹10,000/day plus transport quoted by distance; "out" = outside the usual area.
AREAS = [
    (
        "Navi Mumbai",
        [
            ("Taloja / Kharghar / Kalamboli", "nm"),
            ("Panvel / New Panvel", "nm"),
            ("Belapur / Nerul / Seawoods", "nm"),
            ("Vashi / Sanpada / Turbhe", "nm"),
            ("Airoli / Ghansoli / Rabale / Mahape", "nm"),
            ("Ulwe / Dronagiri", "nm"),
        ],
    ),
    (
        "Thane district",
        [
            ("Thane city / Wagle Estate", "far"),
            ("Kalyan / Dombivli", "far"),
            ("Bhiwandi", "far"),
            ("Ulhasnagar / Ambernath", "far"),
            ("Badlapur", "far"),
        ],
    ),
    (
        "Mumbai",
        [
            ("Eastern suburbs (Chembur / Ghatkopar / Mulund)", "far"),
            ("Western suburbs (Andheri / Goregaon / Borivali)", "far"),
            ("Central / South Mumbai", "far"),
        ],
    ),
    (
        "Raigad",
        [
            ("Uran / JNPT", "far"),
            ("Rasayani / Patalganga", "far"),
            ("Pen", "far"),
            ("Khopoli / Khalapur", "far"),
            ("Alibag", "far"),
        ],
    ),
    ("Other", [("Somewhere else", "out")]),
]

# Words people type into Google, mapped to the phrase shown in the main page's headline.
# Only these fixed phrases are ever shown; the visitor's own text is never put on the page.
KW_MAP = [
    ("hydraulic ladder", "Hydraulic Ladder"),
    ("ladder", "Hydraulic Ladder"),
    ("sky lift", "Sky Lift"),
    ("skylift", "Sky Lift"),
    ("cherry", "Cherry Picker"),
    ("man lift", "Man Lift"),
    ("manlift", "Man Lift"),
    ("aerial", "Aerial Work Platform"),
    ("bucket", "Bucket Truck"),
    ("platform", "Aerial Work Platform"),
    ("boom", "Boom Lift"),
]

JOBS = [
    "Street light / pole light",
    "Hoarding / signboard",
    "Painting / facade / glass cleaning",
    "CCTV / cabling / wiring",
    "Factory or warehouse (high bay, roof, pipes)",
    "Tree trimming",
    "Event / pandal lighting",
    "Something else",
]

NAMES = [
    ("Boom lift", "the standard trade name"),
    ("Hydraulic ladder", "what most site supervisors call it"),
    ("Sky lift", "common with hoarding and signage crews"),
    ("Cherry picker", "the British name, used by many companies"),
    ("Man lift", "used in factories and plants"),
    ("Aerial work platform (AWP)", "the safety-standard term"),
    ("Bucket truck", "a truck with a basket on a boom"),
    ("Seedhi wali gaadi / ladder gaadi", "what many people ask for on the phone"),
]

USES = [
    ("Street and pole lights", "Fixture and lamp changes, wiring repairs and alignment on poles up to 13 m."),
    ("Hoardings and signboards", "Flex changes, lighting and repairs on hoardings, shop and building signs."),
    (
        "Painting, facades and glass",
        "Touch-up painting, facade repairs, glass and ACP cleaning on low-rise buildings.",
    ),
    (
        "CCTV, cabling and wiring",
        "Cameras, cable runs and junction boxes on poles, walls and building fronts.",
    ),
    ("Factories and warehouses", "High bay lights, roof-level cable trays, pipes, ducts and exhaust fans."),
    ("Trees", "Trimming branches near buildings, roads and power lines."),
    ("Events and pandals", "Lighting rigs, decoration and banners for events and festivals."),
    ("Overhead power lines", "Line and pole work, run by our own licensed electrical crew."),
]

# ---- Pages ----------------------------------------------------------------
LOC = "Navi Mumbai, Thane, Mumbai & Raigad"
PAGES = [
    dict(
        slug="rent-boom-lift",
        kw="Boom Lift",
        main=True,
        title=f"Rent a Boom Lift in {LOC} | From ₹10,000/day",
        meta=f"Boom lift on rent with operator in {LOC}. 13 m truck-mounted lift for street lights, hoardings, painting, CCTV and factory work. ₹10,000 per day in Navi Mumbai. Instant quote.",
        kicker="Boom lift on rent with operator",
        intro="Need to work at height for a day or a week? Our 13 m truck-mounted boom lift comes to your site with a trained operator. Get a price in under a minute, then confirm on a call or WhatsApp.",
        alias="Whatever you call it – boom lift, hydraulic ladder, sky lift, cherry picker or man lift – it is the same machine: a truck with a basket on a boom that lifts one or two people and their tools safely to the work.",
        faq=[],
    ),
    dict(
        slug="hydraulic-ladder-on-rent",
        kw="Hydraulic Ladder",
        title=f"Hydraulic Ladder on Rent in {LOC} | ₹10,000/day",
        meta=f"Hydraulic ladder (boom lift) on rent with operator in {LOC}. 13 m truck-mounted, for street lights, hoardings and building work. ₹10,000 per day in Navi Mumbai.",
        kicker="Hydraulic ladder on rent",
        intro="Looking for a hydraulic ladder on hire? What most people call a hydraulic ladder is a truck-mounted boom lift – a basket on a hydraulic arm that takes your worker up to 13 m with a proper railing and harness point, instead of a ladder.",
        alias="A hydraulic ladder, a ladder truck and a boom lift are the same thing for most jobs. Ours is a 13 m truck-mounted unit with a basket, so your worker stands in a guarded platform instead of on a rung.",
        faq=[
            (
                "Is a hydraulic ladder the same as a boom lift?",
                "For most jobs, yes. People say hydraulic ladder for a truck with a hydraulic arm that lifts a worker. Ours is a boom lift with a basket, which is safer than a ladder because the worker stands inside a railing with a harness point.",
            ),
            (
                "How high does your hydraulic ladder go?",
                "Our unit has a 13 m working height, about a 4-storey building or a tall street light pole. If you need more, tell us in the quote form and we will arrange a suitable machine.",
            ),
        ],
    ),
    dict(
        slug="sky-lift-on-rent",
        kw="Sky Lift",
        title=f"Sky Lift on Rent in {LOC} | ₹10,000/day with Operator",
        meta=f"Sky lift on hire in {LOC} for hoardings, signboards, street lights and facades. 13 m truck-mounted boom lift with operator, ₹10,000 per day in Navi Mumbai.",
        kicker="Sky lift on rent",
        intro="Sky lift is what many hoarding, signage and lighting crews call a boom lift. Ours is a 13 m truck-mounted sky lift that comes with an operator, sets up in minutes and moves from one spot to the next on its own wheels.",
        alias="Sky lift, boom lift and cherry picker all mean a basket on a boom. Ours is truck-mounted, so it drives along a road of hoardings or a row of poles without being dismantled.",
        faq=[
            (
                "What is a sky lift?",
                "A sky lift is a boom lift: a basket on a hydraulic arm, usually mounted on a truck, that lifts workers to height. Ours reaches 13 m working height.",
            ),
            (
                "Can the sky lift work on a road?",
                "Yes, it is truck-mounted and sets up on its outriggers at the roadside. For work on public roads you may need permission from the local authority or traffic police; tell us and we will plan for it.",
            ),
        ],
    ),
    dict(
        slug="cherry-picker-on-rent",
        kw="Cherry Picker",
        title=f"Cherry Picker Hire in {LOC} | Truck Mounted, 13 m",
        meta=f"Cherry picker hire in {LOC}. 13 m truck-mounted cherry picker with operator for maintenance, lighting, signage and facade work. ₹10,000 per day in Navi Mumbai.",
        kicker="Cherry picker hire",
        intro="Cherry picker hire for maintenance teams, facility managers and contractors. Our truck-mounted cherry picker reaches 13 m, arrives with its own operator and is ready to work within minutes of reaching your site.",
        alias="Cherry picker is the British name for a boom lift with a basket. Many multinational companies and facility teams use it, while site crews say hydraulic ladder or sky lift. It is the same machine.",
        faq=[
            (
                "Is a cherry picker the same as a boom lift?",
                "Yes. Cherry picker is another name for a boom lift with a personnel basket. Ours is truck-mounted with 13 m working height.",
            ),
            (
                "Do you supply an operator with the cherry picker?",
                "Yes. The lift always comes with our trained operator. Your team works from the basket; the operator handles the machine.",
            ),
        ],
    ),
    dict(
        slug="man-lift-on-rent",
        kw="Man Lift",
        title=f"Man Lift on Rent in {LOC} | Boom Lift with Operator",
        meta=f"Man lift on rent in {LOC} for factory, warehouse and plant maintenance. 13 m truck-mounted boom lift with operator, ₹10,000 per day in Navi Mumbai.",
        kicker="Man lift on rent",
        intro="Man lift on rent for plants, factories and warehouses across Taloja, Turbhe, Thane, Bhiwandi and Raigad. A 13 m truck-mounted boom lift with operator for high bay lights, roof-level cable trays, pipe racks and building maintenance.",
        alias="In plants a man lift means any machine that lifts a person to a work point. Ours is a truck-mounted boom lift with a basket. It suits outdoor and yard work best; for work deep inside a building, a scissor or spider lift may suit better.",
        faq=[
            (
                "Can the man lift work inside a factory?",
                "It works anywhere a truck can drive in and set up on firm ground with enough headroom, such as large sheds, yards and open bays. For tight indoor spaces a scissor or spider lift is better; tell us the job and we will advise.",
            ),
            (
                "Can you work with our plant's permit system?",
                "Yes. Our crew works on industrial sites every day and will follow your gate pass, safety induction and work-at-height permit process.",
            ),
        ],
    ),
]

COMMON_FAQ = [
    (
        "How much does it cost to rent a boom lift?",
        f"₹{RATE:,} per day for an 8-hour shift inside Navi Mumbai, with operator. For Thane, Mumbai, Kalyan, Ambernath, Badlapur and Raigad we add a transport charge based on distance from Taloja. Use the quote form for an estimate.",
    ),
    (
        "How high can it reach?",
        f"{MAX_H} m working height, about a 4-storey building or a tall street light pole. Need more height? Tell us in the form and we will arrange a suitable lift.",
    ),
    (
        "Does an operator come with it?",
        "Yes, every booking includes our trained operator. You cannot hire the machine without the operator.",
    ),
    (
        "How many people can go up in the basket?",
        "One or two people with their hand tools. The basket is for people and tools, not for lifting heavy material – that is a crane job.",
    ),
    (
        "What do you need at the site?",
        "Truck access to the work point, firm ground for the outriggers, and enough space to set up. Tell us about overhead power lines, gate passes or permits in advance.",
    ),
    (
        "How soon can I book?",
        "Call or WhatsApp with your date. Availability depends on bookings that day; we confirm on the call.",
    ),
    (
        "Which areas do you cover?",
        "Navi Mumbai, Panvel, Taloja, Thane, Kalyan, Dombivli, Bhiwandi, Ambernath, Badlapur, Mumbai and Raigad (Uran, Pen, Rasayani, Khopoli, Alibag) – roughly 55 km around our Taloja base.",
    ),
]

# ---- Styles ---------------------------------------------------------------
CSS = asset("lift.css") + asset("enquiry.css")

ICON = {
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3a.5.5 0 0 0 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3z"/></svg>',
    "calc": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M6 3h12a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zm2 4h8M8 12h2m4 0h2m-8 4h2m4 0h2"/></svg>',
}

# Service-area map: ~55 km circle around Taloja. Positions are approximate (1 km ≈ 3.5 px).
MAP = """<svg viewBox="104 0 440 404" role="img" aria-labelledby="mapt mapd" style="width:100%;height:auto">
<title id="mapt">Service area map</title><desc id="mapd">A circle of about 55 km around our Taloja MIDC base covering Mumbai, Thane, Kalyan, Ambernath, Badlapur, Navi Mumbai, Panvel and Raigad up to Alibag and Khopoli.</desc>
<circle cx="340" cy="200" r="192" fill="#ffb800" fill-opacity=".12" stroke="#14171a" stroke-width="1.5" stroke-dasharray="7 6"/>
<circle cx="340" cy="200" r="62" fill="#ffb800" fill-opacity=".28"/>
<g fill="#14171a"><circle cx="226" cy="258" r="5"/><circle cx="241" cy="177" r="5"/><circle cx="285" cy="146" r="5"/><circle cx="344" cy="130" r="5"/><circle cx="366" cy="150" r="5"/><circle cx="391" cy="168" r="5"/><circle cx="296" cy="192" r="5"/><circle cx="336" cy="232" r="5"/><circle cx="278" cy="270" r="5"/><circle cx="333" cy="324" r="5"/><circle cx="248" cy="363" r="5"/><circle cx="421" cy="305" r="5"/><circle cx="318" cy="108" r="5"/></g>
<circle cx="340" cy="200" r="9" fill="#d93a2b" stroke="#fff" stroke-width="3"/>
<g font-family="Inter,sans-serif" font-size="17" fill="#14171a">
<text x="354" y="205" font-weight="700">Taloja base</text>
<text x="218" y="252" text-anchor="end">South Mumbai</text><text x="233" y="182" text-anchor="end">Andheri</text><text x="277" y="151" text-anchor="end">Thane</text>
<text x="310" y="104" text-anchor="end">Bhiwandi</text><text x="353" y="126">Kalyan</text><text x="375" y="147">Ambernath</text><text x="400" y="174">Badlapur</text>
<text x="288" y="197" text-anchor="end">Vashi</text><text x="346" y="241">Panvel</text><text x="272" y="292" text-anchor="end">Uran / JNPT</text>
<text x="343" y="329">Pen</text><text x="240" y="368" text-anchor="end">Alibag</text><text x="430" y="310">Khopoli</text></g>
</svg>"""


def _areas_select():
    o = ['<option value="">Select your area</option>']
    for g, items in AREAS:
        o.append(
            f'<optgroup label="{esc(g)}">'
            + "".join(f'<option value="{esc(l)}" data-z="{z}">{esc(l)}</option>' for l, z in items)
            + "</optgroup>"
        )
    return "".join(o)


def quote_form():
    chips = "".join(f'<label><input type="radio" name="job" value="{esc(j)}">{esc(j)}</label>' for j in JOBS)
    return render(
        "quote-form",
        chips=chips,
        areas=_areas_select(),
        rate=f"{RATE:,}",
        whatsapp_icon=ICON["wa"],
        phone=PHONE,
        phone_icon=ICON["phone"],
        phone_text=PHONE_TXT,
    )


SCRIPT = "<script>" + asset("enquiry.js") + asset("lift-site.js") + "</script>"


def page_html(p, ext, mode, PG, header=None):
    canon = SITE + p["slug"] + ".php"
    home = "/" if mode == "deploy" else "index.html"
    faq = p["faq"] + COMMON_FAQ
    conv = LIFT_ADS_CONVERSION or PG.ADS_CONVERSION
    ld = [
        {
            "@type": "Service",
            "@id": canon + "#service",
            "name": f"{p['kw']} on rent",
            "serviceType": "Boom lift rental with operator",
            "alternateName": [
                "Boom lift on rent",
                "Hydraulic ladder on rent",
                "Sky lift on rent",
                "Cherry picker hire",
                "Man lift on rent",
            ],
            "description": p["meta"],
            "url": canon,
            "provider": {"@id": SITE + "#business"},
            "areaServed": [
                "Navi Mumbai",
                "Panvel",
                "Thane",
                "Kalyan",
                "Dombivli",
                "Bhiwandi",
                "Ambernath",
                "Badlapur",
                "Mumbai",
                "Raigad",
            ],
            "offers": {
                "@type": "Offer",
                "priceCurrency": "INR",
                "price": RATE,
                "description": "Per day, 8-hour shift, with operator, inside Navi Mumbai",
                "priceSpecification": {
                    "@type": "UnitPriceSpecification",
                    "price": RATE,
                    "priceCurrency": "INR",
                    "unitText": "DAY",
                },
            },
        },
        {
            "@type": "Electrician",
            "@id": SITE + "#business",
            "name": "Safeline Electricals",
            "url": SITE,
            "telephone": "+91-9372156520",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Plot No. ISP-10, MIDC Taloja Industrial Area",
                "addressLocality": "Navi Mumbai",
                "addressRegion": "Maharashtra",
                "postalCode": "410208",
                "addressCountry": "IN",
            },
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
                {"@type": "ListItem", "position": 2, "name": f"{p['kw']} on rent", "item": canon},
            ],
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faq
            ],
        },
    ]
    tags = ""
    if mode == "deploy":
        if PG.ADS_ID:  # Ads tag without the site-wide page-view conversion; conversions fire on leads only
            tags += (
                f'\n<script async src="https://www.googletagmanager.com/gtag/js?id={PG.ADS_ID}"></script>'
                f"\n<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{PG.ADS_ID}');</script>"
            )
        if PG.GTM_ID:
            tags += f"\n<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{PG.GTM_ID}');</script>"
    h1 = (
        f'Rent a <em id="kw">{esc(p["kw"])}</em> in Navi Mumbai, Thane, Mumbai &amp; Raigad'
        if p.get("main")
        else f"<em>{esc(p['kw'])}</em> on Rent in Navi Mumbai, Thane, Mumbai &amp; Raigad"
    )
    names = "".join(f"<li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in NAMES)
    uses = "".join(f"<li><h3>{esc(a)}</h3><p>{esc(b)}</p></li>" for a, b in USES)
    faqh = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    alist = "".join(
        f"<li><b>{esc(g)}</b>{esc(', '.join(l.split(' (')[0] for l, _ in items))}</li>"
        for g, items in AREAS
        if g != "Other"
    )
    script = (
        SCRIPT.replace("__WA__", WA)
        .replace("__RATE__", str(RATE))
        .replace("__MAXH__", str(MAX_H))
        .replace("__DEPLOY__", "true" if mode == "deploy" else "false")
        .replace("__CONV__", json.dumps(conv if mode == "deploy" and PG.ADS_CONVERSION_MODE == "leads" else ""))
        .replace("__KW__", json.dumps(KW_MAP))
        .replace("__MAIN__", "true" if p.get("main") else "false")
    )
    body = render(
        "lift",
        title=esc(p["title"]),
        meta=esc(p["meta"]),
        canon=canon,
        site=SITE,
        tags=tags,
        schema=json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False),
        css=CSS,
        header=header
        or f'''<header class="top"><div class="w">\n <div class="brand"><a href="{home}"><img src="img/logo-header.png" alt="Safeline Electricals – home" width="120" height="42"></a><a class="bl" href="rent-boom-lift{ext}"><span>Rent a Boom Lift<small>by Safeline Electricals, Taloja</small></span></a></div>\n <div class="tact"><a class="tl" href="tel:{PHONE}" style="font-weight:700;text-decoration:none">{PHONE_TXT}</a><a class="btn ln" href="tel:{PHONE}">{ICON["phone"]}Call</a><a class="btn hv" href="#quote">Get price</a></div>\n</div></header>''',
        home=home,
        keyword=esc(p["kw"]),
        kicker=esc(p["kicker"]),
        h1=h1,
        intro=esc(p["intro"]),
        height=MAX_H,
        thousands=RATE // 1000,
        calculator_icon=ICON["calc"],
        whatsapp=WA,
        whatsapp_icon=ICON["wa"],
        phone=PHONE,
        phone_icon=ICON["phone"],
        phone_text=PHONE_TXT,
        form=quote_form().replace("__EXT__", ext),
        names=names,
        alias=esc(p["alias"]),
        uses=uses,
        rate=f"{RATE:,}",
        areas=alist,
        svg=MAP,
        ext=ext,
        faq=faqh,
        links="".join((f'''<li><a href="{x["slug"]}{ext}">{esc(x["kw"])} on rent</a></li>''' for x in PAGES)),
        script=script,
    )
    return body


def build(out, ext, mode, PG, header=None):
    """Write the boom lift pages into `out`. Returns the page slugs (for the sitemap).
    `header` is the main site's header HTML (from build.py), so these pages share its navigation."""
    if header:
        header = header.replace("<header>", '<header class="site">', 1).replace(
            'href="#contact" data-svc=""', 'href="#quote"'
        )
    for p in PAGES:
        with open(os.path.join(out, p["slug"] + ext), "w", encoding="utf-8") as fh:
            fh.write(page_html(p, ext, mode, PG, header))
    if mode == "deploy":
        shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lift-quote.php"), out)
    return [p["slug"] for p in PAGES]
