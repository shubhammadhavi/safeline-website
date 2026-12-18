import settings
from articles import guide_card
from components import (
    AREAS,
    CHECK,
    CONTACT,
    FOOTER,
    GPHOTO,
    LIFT_CTA,
    MBAR,
    PHOTO_CAP,
    SCRIPT,
    client_logos_html,
    esc,
    faq_html,
    faq_ld,
    fill,
    service_photo,
    tool_card,
    tophead,
    u,
)
from rendering import asset, render
from schedule import FUTURE_GUIDES, PUB_GUIDES, pub_ts
from seo import BIZ, head
from service_steps import process
from services import GROUPS, LOC, S
from settings import EXT, HOME, MODE, SITE


def service_page(s):
    canon = SITE + s["slug"] + ".php"
    others = "".join(
        f'<li><a href="{u(o["slug"])}"{" aria-current=page" if o is s else ""}>{esc(o["name"])}</a></li>'
        for o in S
    )
    secs = "".join(f"<h2>{esc(h)}</h2>{fill(b)}" for h, b in s["sections"])
    ld = [
        BIZ,
        {
            "@type": "Service",
            "name": s["h1"],
            "serviceType": s["name"],
            "description": s["meta"],
            "provider": {"@id": SITE + "#business"},
            "areaServed": ["Mumbai", "Navi Mumbai", "Thane", "Raigad", "Maharashtra"],
            "url": canon,
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
                {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "services.php"},
                {"@type": "ListItem", "position": 3, "name": s["name"], "item": canon},
            ],
        },
        faq_ld(s["faq"]),
    ]
    name = esc(s["name"])
    photo, caption = service_photo(s["slug"])
    process_title, steps = process(s["name"])
    return (
        head(s["title"], s["meta"], canon, ld)
        + tophead(False)
        + render(
            "service",
            home=HOME,
            ext=EXT,
            name=name,
            heading=esc(s["h1"]),
            intro=esc(s["intro"]),
            lift=LIFT_CTA if s["slug"] == "truck-mounted-boom-lift-rental-service-for-industrial" else "",
            photo=photo,
            caption=caption,
            process_title=process_title,
            glance="".join((f"<li>{CHECK}<span>{esc(g)}</span></li>" for g in s["glance"])),
            sections=secs,
            location=LOC,
            areas=AREAS,
            faq=faq_html(s["faq"]),
            tool=tool_card(s["slug"]),
            others=others,
            steps=steps,
        )
        + CONTACT
        + "\n</main>\n"
        + FOOTER
        + "\n"
        + MBAR
        + "\n"
        + SCRIPT
        + "\n</body>\n</html>\n"
    )


def home_page():
    cards = []
    icons = {
        "Substations & HT": "sub",
        "LT & building services": "panel",
        "Maintenance & approvals": "wrench",
        "Lighting & equipment": "light",
    }
    blurbs = {
        "Substations & HT": "Supply, erection, testing and commissioning up to 33 kV.",
        "LT & building services": "Panels, earthing, cable trays and DG sets for plants and buildings.",
        "Maintenance & approvals": "Keep the plant running and the approvals in place.",
        "Lighting & equipment": "Outdoor lighting for industrial areas, plus equipment on hire.",
    }
    for g in GROUPS:
        items = "".join(
            f'<li><a href="{u(s["slug"])}">{esc(s["name"])}</a></li>' for s in S if s["group"] == g
        )
        cards.append(
            f'<article class="svc"><img src="img/photos/{GPHOTO[g]}.webp" alt="{esc(PHOTO_CAP[GPHOTO[g]])}" width="400" height="250" loading="lazy" decoding="async"><div class="ic"><svg><use href="#i-{icons[g]}"/></svg></div><h3>{esc(g)}</h3><p style="color:var(--mute);font-size:15px">{blurbs[g]}</p><ul>{items}</ul><button type="button" data-svc="">Request a quote →</button></article>'
        )
    F = [
        (
            "Which areas do you serve?",
            "We work mainly in Navi Mumbai, Thane, Raigad and Mumbai. Projects in other states are taken up depending on scope.",
        ),
        (
            "Are you a licensed electrical contractor?",
            "Yes. We hold Government electrical contractor licence MC-11434 (A-Class) and PWD Class “A” registration.",
        ),
        (
            "Can you get MSEDCL load sanction for our plant?",
            "Yes. We handle MSEDCL and PWD liaisoning for new connections and load enhancement up to 5000 KVA.",
        ),
        (
            "Do you offer annual maintenance contracts?",
            "Yes. Our electrical AMC covers preventive and breakdown maintenance, including 22 kV indoor and outdoor substations.",
        ),
        (
            "Can you share documents for vendor registration?",
            "Yes. Request our company profile through the form and we will send the licence, registration and statutory details.",
        ),
    ]
    logos = client_logos_html()
    if MODE == "deploy":
        # Scheduled backlog plus the three newest already live; PHP shows the first three
        # whose time has come, so the band rotates on its own with no rebuild.
        latest = "<?php $sl_n = 0; ?>" + "".join(
            "<?php if ($sl_n < 3 && time() >= %d) { $sl_n++; ?>%s<?php } ?>" % (pub_ts(g), guide_card(g))
            for g in FUTURE_GUIDES + PUB_GUIDES[:3]
        )
    else:
        latest = "".join(guide_card(g) for g in PUB_GUIDES[:3])
    slides = [
        ("stock/transformer-yard.webp", "High-voltage transformer at an outdoor substation"),
        ("stock/substation-yard.webp", "22 kV / 33 kV outdoor substation yard"),
        ("stock/switchgear.webp", "Industrial LT & HT switchgear panels"),
        ("stock/engineers-drawings.webp", "Engineers reviewing substation drawings & approvals"),
        ("stock/site-survey.webp", "Site survey and load inspection"),
        ("stock/engineering-team.webp", "Engineering team on site (representative image)"),
        ("stock/hv-switchgear-yard.jpg", "High-voltage switchgear installation"),
        ("stock/outdoor-transformer-unit.jpg", "Outdoor distribution transformer unit"),
        ("stock/electrical-switchgear-bay.jpg", "Electrical switchgear bay"),
        ("stock/high-mast-lamp.jpg", "Industrial high-mast lighting installation"),
        ("hero-substation.webp", "Substation erection, testing and commissioning"),
    ]
    imgs = "".join(
        '<img src="img/photos/'
        + f
        + '" alt="'
        + esc(c)
        + '" width="800" height="500" class="'
        + ("on" if i == 0 else "")
        + '" '
        + ('fetchpriority="high"' if i == 0 else 'loading="lazy" decoding="async"')
        + ">"
        for i, (f, c) in enumerate(slides)
    )
    dots = "".join(
        f'<button type="button" aria-label="Show photo {i + 1}" class="{"on" if i == 0 else ""}"></button>'
        for i in range(len(slides))
    )
    hero_slide = (
        f'<figure class="hslide" id="hslide"><div class="hs-track">{imgs}'
        f'<button type="button" class="hs-nav hs-prev" aria-label="Previous photo">‹</button>'
        f'<button type="button" class="hs-nav hs-next" aria-label="Next photo">›</button></div>'
        f'<figcaption class="hs-bar"><span id="hs-cap">{esc(slides[0][1])}</span><span class="hs-dots">{dots}</span></figcaption></figure>'
        + "<script>"
        + asset("slider.js")
        + "</script>"
    )
    body = render(
        "home",
        slider=hero_slide,
        contact=CONTACT,
        latest=latest,
        cards="".join(cards),
        logos=logos,
        faq=faq_html(F),
        heading=esc(settings.HOME_H1),
        ext=EXT,
    )
    canon = SITE
    title = settings.HOME_TITLE
    meta = settings.HOME_META
    return (
        head(title, meta, canon, [BIZ, faq_ld(F)])
        + tophead(True)
        + body
        + "\n"
        + FOOTER
        + "\n"
        + MBAR
        + "\n"
        + SCRIPT
        + "\n</body>\n</html>\n"
    )
