import json
import os
import re
import shutil

import calcs as CL
import pages as PG
import settings
from articles import blog_body, contact_script, guide_page
from careers import CAREERS_BODY, CAREERS_CSS, CAREERS_JS, JOBS, OPEN_JOBS, job_page
from company import (
    NOTFOUND,
    PRIVACY,
    PRODUCT_CSS,
    about_body,
    clients_body,
    contact_body,
    product_body,
    services_body,
    statutory_body,
    tools_body,
)
from components import band, esc, fill, polish, simple_page, tophead, u
from content import Service
from landing import home_page, service_page
from regions import (
    MH_LD,
    MH_META,
    MH_TITLE,
    MUMBAI_LD,
    MUMBAI_META,
    MUMBAI_TITLE,
    RAIGAD_LD,
    RAIGAD_META,
    RAIGAD_TITLE,
    THANE_LD,
    THANE_META,
    THANE_TITLE,
    maharashtra_body,
    mumbai_body,
    raigad_body,
    thane_body,
)
from rendering import asset, render
from schedule import ALL_GUIDES, BUILD_GUIDES, PUB_GUIDES, pub_dt, pub_ts
from services import LOC, REDIRECTS, S
from settings import EXT, MODE, NOW_IST, SITE

for service in S:
    Service.model_validate(service)
OUT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "site" if MODE == "deploy" else "preview"
)
CALC_BODY = render("load")
CALC_JS = "<script>" + asset("calc.js") + "</script>"
STATIC_PAGES = [
    "services",
    "electrical-contractor-in-mumbai",
    "electrical-contractor-in-thane",
    "electrical-contractor-in-raigad",
    "electrical-contractor-in-maharashtra",
    "calculators",
    "power-factor-calculator",
    "ht-lt-connection-check",
    "load-calculator",
    "careers",
    "profile",
    "contact",
    "clients",
    "statuary",
    "tools",
    "product",
    "blog",
    "privacy-policy",
]
EXTRA_PAGES = STATIC_PAGES + [j["slug"] for j in OPEN_JOBS] + [g["slug"] for g in PUB_GUIDES]


def build():
    from pathlib import Path

    import boomlift
    from validation import unique, validate

    unique(
        ["index", "404", "send", "quota", "sitemap", "notify-deploy", "lift-quote", "turnstile-secret"]
        + [s["slug"] for s in S]
        + STATIC_PAGES
        + [j["slug"] for j in JOBS]
        + [g["slug"] for g in ALL_GUIDES]
        + [p["slug"] for p in boomlift.PAGES]
    )

    def write_page(name: str, text: str):
        (Path(OUT) / (name + EXT)).write_text(polish(text), encoding="utf-8")

    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(os.path.dirname(__file__), "img"), os.path.join(OUT, "img"))
    write_page("index", home_page())
    for s in S:
        write_page(s["slug"], service_page(s))
    write_page(
        "services",
        simple_page(
            "services",
            f"Electrical Contracting Services in {LOC} | Safeline Electricals",
            f"All services of Safeline Electricals, A-Class licensed electrical contractor in {LOC}: substations, transformers, HT/LT cabling up to 33 kV, L.T. panels, earthing, MSEDCL liaisoning, electrical AMC, lighting and boom lift rental.",
            "Our services",
            f"HT and LT electrical works, approvals and maintenance for industry across {LOC} – choose a service for scope, specifications and FAQs.",
            services_body(),
            crumb="Services",
        ),
    )

    def hub_body():
        cards = "".join(
            f'<article class="scard"><div><h3><a href="{sl}{EXT}">{esc(t)}</a></h3><p>{esc(d)}</p><span aria-hidden="true">Open →</span></div></article>'
            for sl, t, d in CL.CALC_HUB
        )
        return band(
            f'<div class="scards">{cards}</div><p class="meta" id="contact" style="margin-top:20px;scroll-margin-top:100px">Planning estimates only. <a href="contact{EXT}#contact" style="color:var(--acc)">Discuss your estimate with an engineer</a>.</p>'
        )

    write_page(
        "calculators",
        simple_page(
            "calculators",
            "Free Electrical Calculators – Power Factor, HT/LT, Load | Safeline Electricals",
            "Free calculators from Safeline Electricals, Navi Mumbai: power factor savings and APFC size, HT or LT connection check, and load & transformer size.",
            "Free electrical calculators",
            "Quick planning tools for plant owners and engineers in Maharashtra.",
            hub_body(),
            contact=False,
            crumb="Calculators",
        ),
    )
    pf_js = CL.PF_JS.replace("__PRICE__", json.dumps(CL.APFC_PRICE_PER_KVAR))
    write_page(
        "power-factor-calculator",
        simple_page(
            "power-factor-calculator",
            "Power Factor Calculator – Savings & APFC Panel Size | Safeline Electricals, Navi Mumbai",
            "Free power factor calculator: enter kWh and kVAh from your electricity bill to see your power factor, the extra you are billed each month, and the APFC capacitor size needed.",
            "Power factor savings calculator",
            "Find out how much a low power factor adds to your electricity bill, and the capacitor (APFC) panel size that fixes it.",
            fill(CL.PF_BODY),
            pf_js,
            crumb="Power factor calculator",
            mid=("Calculators", "calculators"),
        ),
    )
    write_page(
        "ht-lt-connection-check",
        simple_page(
            "ht-lt-connection-check",
            "HT or LT Connection? Quick Check for MSEDCL Supply | Safeline Electricals",
            "Free quick check: enter your load in kVA to see the likely MSEDCL supply voltage (LT, 11, 22 or 33 kV), the transformer and equipment your site needs, and the documents to keep ready.",
            "HT or LT connection? Quick check",
            "Enter your load to see the likely supply voltage, what your site will need and the documents to keep ready.",
            fill(CL.HTLT_BODY),
            CL.HTLT_JS,
            crumb="HT or LT check",
            mid=("Calculators", "calculators"),
        ),
    )
    write_page(
        "load-calculator",
        simple_page(
            "load-calculator",
            "Electrical Load & Transformer Size Calculator | Safeline Electricals, Navi Mumbai",
            "Estimate your connected load, maximum demand (kVA) and transformer size before applying for an MSEDCL new connection or load enhancement. Free tool by Safeline Electricals, Navi Mumbai.",
            "Electrical load & transformer size calculator",
            "A quick planning estimate of your connected load, maximum demand and transformer size – before you apply for a new connection or load enhancement.",
            CALC_BODY.replace("{u_msedcl}", u("msedcl-load-sanction-navi-mumbai")).replace(
                "{u_insp}", u("electrical-inspector-approval-navi-mumbai")
            ),
            CALC_JS,
            crumb="Load calculator",
            mid=("Calculators", "calculators"),
        ),
    )
    write_page(
        "electrical-contractor-in-mumbai",
        simple_page(
            "electrical-contractor-in-mumbai",
            MUMBAI_TITLE,
            MUMBAI_META,
            "Top A-Class Electrical Contractor in Mumbai",
            "Govt. A-Class licensed (MC-11434) HT & LT electrical contractor serving factories, warehouses, commercial buildings and PSUs across Andheri MIDC, Marol, Wadala, Chembur, Trombay & Greater Mumbai.",
            mumbai_body(),
            crumb="Mumbai Electrical Contractor",
            ld_extra=MUMBAI_LD,
        ),
    )
    write_page(
        "electrical-contractor-in-thane",
        simple_page(
            "electrical-contractor-in-thane",
            THANE_TITLE,
            THANE_META,
            "A-Class Electrical Contractor in Thane & Bhiwandi",
            "Serving manufacturing plants in Wagle Estate, Dombivli, Ambernath & Badlapur MIDC and logistics/cold-storage parks in Bhiwandi with HT/LT works, MSEDCL approvals and 22 kV AMC.",
            thane_body(),
            crumb="Thane Electrical Contractor",
            ld_extra=THANE_LD,
        ),
    )
    write_page(
        "electrical-contractor-in-raigad",
        simple_page(
            "electrical-contractor-in-raigad",
            RAIGAD_TITLE,
            RAIGAD_META,
            "A-Class Electrical Contractor in Raigad & Panvel",
            "Headquartered in MIDC Taloja, delivering 22/33 kV substations, flameproof (FLP) installations, chemical earthing and MSEDCL approvals across Panvel, Patalganga, Khopoli, Roha & Mahad MIDC.",
            raigad_body(),
            crumb="Raigad Electrical Contractor",
            ld_extra=RAIGAD_LD,
        ),
    )
    write_page(
        "electrical-contractor-in-maharashtra",
        simple_page(
            "electrical-contractor-in-maharashtra",
            MH_TITLE,
            MH_META,
            "Govt. A-Class Electrical Contractor Across Maharashtra",
            "PWD Class 'A' (Unlimited Value) & NSIC-registered contractor executing turnkey 33 kV substations, HT/LT infrastructure and PSU projects across Pune, Nashik, Aurangabad, Nagpur, Kolhapur & MMR.",
            maharashtra_body(),
            crumb="Maharashtra Electrical Contractor",
            ld_extra=MH_LD,
        ),
    )
    write_page(
        "profile",
        simple_page(
            "profile",
            "About Safeline Electricals – Electrical Contractor in Navi Mumbai since 1997",
            "Safeline Electricals: A-Class Government licensed electrical contractor in MIDC Taloja, Navi Mumbai, established 1997 by Harish Madavi. Electrical, mechanical and civil work for government, PSU and industry.",
            "About Safeline Electricals",
            "A-Class Government licensed electrical contractor, established in 1997 in MIDC Taloja, Navi Mumbai.",
            about_body(),
            contact=False,
            crumb="About us",
        ),
    )
    write_page(
        "contact",
        simple_page(
            "contact",
            "Contact Safeline Electricals – Electrical Contractor, MIDC Taloja, Navi Mumbai",
            "Contact Safeline Electricals, MIDC Taloja, Navi Mumbai: call +91 93721 56520 or +91 81048 61607, WhatsApp, email safelineelectricals@gmail.com, or send an enquiry.",
            "Contact us",
            "Call, WhatsApp or email us, or send your requirement through the form below.",
            contact_body(),
            extra_js=contact_script(),
            crumb="Contact",
        ),
    )
    write_page(
        "clients",
        simple_page(
            "clients",
            "Our Clients – Government, PSU & Industry | Safeline Electricals, Navi Mumbai",
            "Clients of Safeline Electricals include Indian Oil, MIDC, SAIL, Central and Maharashtra State Warehousing Corporations, Asian Paints, Exide Industries and Deepak Fertilizers.",
            "Our clients",
            "Government bodies, PSUs and private industry across Navi Mumbai, Mumbai, Thane and Raigad.",
            clients_body(),
            contact=False,
            crumb="Clients",
        ),
    )
    write_page(
        "statuary",
        simple_page(
            "statuary",
            "Statutory Details & Registrations | Safeline Electricals",
            "Statutory details of Safeline Electricals: Government electrical contractor licence MC-11434 (A-Class), PWD Class A registration, MSME, Udyam and NSIC registration, PF & ESIC, bank solvency.",
            "Statutory details",
            "Licences and registrations of Safeline Electricals, for vendor registration and tenders.",
            statutory_body(),
            contact=False,
            crumb="Statutory details",
            mid=("About us", "profile"),
        ),
    )
    write_page(
        "tools",
        simple_page(
            "tools",
            "Tools & Plant | Safeline Electricals, Navi Mumbai",
            "List of tools, plant and testing equipment of Safeline Electricals: meggers, earth testers, crimping tools up to 400 sq mm, cable jacks, welding machines and a 13 m boom lift.",
            "Tools & plant",
            "Equipment our teams use for installation, testing and maintenance.",
            tools_body(),
            contact=False,
            crumb="Tools & plant",
            mid=("About us", "profile"),
        ),
    )
    write_page(
        "product",
        simple_page(
            "product",
            "Electrical Products We Supply | Safeline Electricals, Navi Mumbai",
            "Electrical products supplied by Safeline Electricals: street light and FLP fittings, RMUs, HT metering kiosks, transformers, L.T. panels, DG sets, HT/LT cables, poles and chemical earthing.",
            "Products we supply",
            "Electrical equipment and materials we supply, with or without installation.",
            product_body(),
            crumb="Products",
        ).replace("</style>", PRODUCT_CSS + "</style>", 1),
    )
    write_page(
        "blog",
        simple_page(
            "blog",
            "Guides for Electrical Projects in Maharashtra | Safeline Electricals",
            "Practical guides from Safeline Electricals: MSEDCL new connection and load sanction, choosing an HT or LT connection, and earthing testing for factories.",
            "Guides",
            "Practical guides for plant owners and engineers planning electrical work in Maharashtra.",
            blog_body(),
            contact=False,
            crumb="Guides",
        ),
    )
    for g in BUILD_GUIDES:
        _page = guide_page(g)
        if MODE == "deploy" and pub_dt(g) > NOW_IST:
            _page = (
                "<?php if (time() < %d) { http_response_code(404); "
                "include __DIR__ . '/404.php'; exit; } ?>\n" % pub_ts(g)
            ) + _page
        write_page(g["slug"], _page)
    write_page(
        "privacy-policy",
        simple_page(
            "privacy-policy",
            "Privacy Policy | Safeline Electricals",
            "How Safeline Electricals collects, uses and protects personal information shared through this website, WhatsApp, phone and email.",
            "Privacy policy",
            "How we handle the information you share with us.",
            PRIVACY,
            contact=False,
            crumb="Privacy policy",
        ),
    )
    _404_html = simple_page(
        "404",
        "Page not found | Safeline Electricals",
        "The page you are looking for could not be found.",
        "Page not found",
        "Sorry, we couldn't find that page.",
        NOTFOUND,
        contact=False,
        crumb="Page not found",
        noindex=True,
    )
    if MODE == "deploy":
        _404_html = "<?php http_response_code(404); ?>\n" + _404_html
    write_page("404", _404_html)
    open(os.path.join(OUT, "careers" + EXT), "w", encoding="utf-8").write(
        polish(
            simple_page(
                "careers",
                "Careers – Electrician Jobs in Navi Mumbai (Taloja MIDC) | Safeline Electricals",
                "Electrician jobs at Safeline Electricals, Taloja MIDC, Navi Mumbai. We hire ITI electricians for industrial electrical projects across Navi Mumbai, Thane and Raigad.",
                "Careers at Safeline Electricals",
                "We hire ITI electricians and site staff for industrial electrical projects across Navi Mumbai, Thane and Raigad.",
                CAREERS_BODY,
                extra_js=CAREERS_JS if OPEN_JOBS else "",
                contact=False,
                crumb="Careers",
            )
        )
        .replace("</style>", CAREERS_CSS + "</style>", 1)
        .replace(
            f'<a href="careers{EXT}">Careers</a></nav>',
            f'<a href="careers{EXT}" aria-current="page">Careers</a></nav>',
            1,
        )
    )
    for j in JOBS:
        write_page(j["slug"], job_page(j).replace("</style>", CAREERS_CSS + "</style>", 1))

    # Rent a Boom Lift landing pages (own design and form handler, see boomlift.py)

    BOOMLIFT_PAGES = boomlift.build(OUT, EXT, MODE, settings, header=polish(tophead(False)))

    if MODE == "deploy":
        import sitemaps

        urls = (
            [SITE]
            + [SITE + s["slug"] + ".php" for s in S]
            + [SITE + x + ".php" for x in EXTRA_PAGES]
            + [SITE + x + ".php" for x in BOOMLIFT_PAGES]
        )
        sitemaps.write(OUT, SITE, urls, {SITE + g["slug"] + ".php": pub_dt(g) for g in ALL_GUIDES}, NOW_IST)
        open(os.path.join(OUT, "robots.txt"), "w").write(
            f"# Safeline Electricals - search engines may crawl the whole site\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\nSitemap: {SITE}sitemap.php\n"
        )
        allr = dict(REDIRECTS)
        allr.update(PG.OLD_REDIRECTS)
        rules = (
            "# Specific old URLs -> new pages (single-hop 301s, placed BEFORE canonical rules)\n"
            "RewriteCond %{THE_REQUEST} \\s/index\\.php[\\s?] [NC]\n"
            "RewriteRule ^index\\.php$ https://safelineelectricals.com/ [R=301,L]\n"
            'RewriteRule "^government-licensed(?:\\s|%20)-electrical-contractor\\.php$" https://safelineelectricals.com/electrical-contractor-in-maharashtra.php [R=301,L,NC]\n'
            + "".join(f"RewriteRule ^{re.escape(a)}$ {SITE}{b} [R=301,L]\n" for a, b in allr.items())
        )
        open(os.path.join(OUT, ".htaccess"), "w").write(
            "# Safeline Electricals – 301 redirects & single-hop canonicalization (mod_rewrite)\n"
            "ErrorDocument 404 /404.php\n\n"
            "# Never serve the Turnstile secret, even if PHP is ever disabled\n"
            '<Files "turnstile-secret.php">\n  Require all denied\n</Files>\n\n'
            "RewriteEngine On\n\n" + rules + "\n# Force https and non-www in a SINGLE hop\n"
            "RewriteCond %{HTTPS} off [OR]\n"
            "RewriteCond %{HTTP_HOST} ^www\\. [NC]\n"
            "RewriteRule ^(.*)$ https://safelineelectricals.com/$1 [R=301,L]\n"
        )
        shutil.copy(os.path.join(os.path.dirname(__file__), "send.php"), OUT)
        shutil.copy(os.path.join(os.path.dirname(__file__), "notify-deploy.php"), OUT)
        shutil.copy(Path(__file__).with_name("quota.php"), OUT)
        validate(
            Path(OUT),
            NOW_IST.date(),
            {"404.php"} | {j["slug"] + ".php" for j in JOBS if j not in OPEN_JOBS},
            {g["slug"] + ".php" for g in ALL_GUIDES if g not in PUB_GUIDES},
            allr,
        )
    print(MODE, sorted(os.listdir(OUT)))
