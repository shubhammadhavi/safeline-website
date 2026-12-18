from company import reg_table
from components import band, esc, faq_html, faq_ld, u
from rendering import render
from services import S
from settings import EXT, SITE

MUMBAI_FAQ = [
    (
        "Do you execute electrical contracting projects in Greater Mumbai as well as Navi Mumbai?",
        "Yes. While our workshop and head office are in Taloja MIDC, Navi Mumbai, our teams execute HT/LT installations, substations, panel upgrades and electrical AMC across Mumbai including Andheri MIDC, Marol, Saki Naka, Kurla, Wadala, Sewri, Mazgaon, Chembur and Trombay.",
    ),
    (
        "What licences and registrations do you hold for Mumbai industrial & PSU tenders?",
        "Safeline Electricals holds Government Electrical Contractor Licence MC-11434 (A-Class), PWD Class 'A' registration, MSME / Udyam and NSIC registration, and ₹1 crore bank solvency, established since 1997.",
    ),
    (
        "Can you handle HT substations, LT panels and Electrical Inspector approvals in Mumbai?",
        "Yes. We undertake 11 kV / 22 kV / 33 kV substations, transformer erection, RMUs, LT & APFC panels, earthing systems, Electrical Inspector plan & charging approvals, and utility liaisoning.",
    ),
    (
        "Do you provide annual electrical maintenance (AMC) for Mumbai factories and warehouses?",
        "Yes. We provide preventive and breakdown AMC for factories, commercial complexes, oil/chemical terminals and warehouses across Mumbai, Navi Mumbai and Thane.",
    ),
]


def mumbai_body():
    svcs = "".join(f'<li><a href="{u(s["slug"])}">{esc(s["name"])}</a></li>' for s in S[:12])
    return (
        band(render("mumbai", svcs=svcs, ext=EXT, registration=reg_table()))
        + f'<section class="band" style="padding-top:0"><div class="wrap" style="max-width:820px"><h2>Frequently asked questions – Mumbai electrical projects</h2>{faq_html(MUMBAI_FAQ)}</div></section>'
    )


MUMBAI_TITLE = "Top Electrical Contractor in Mumbai | Govt. A-Class Licensed | Safeline Electricals"
MUMBAI_META = "Top Government A-Class licensed electrical contractor in Mumbai (MC-11434, est. 1997). HT/LT works up to 33 kV, substations, LT panels, earthing, MSEDCL/PWD liaisoning and AMC across Andheri MIDC, Marol, Wadala, Chembur, Trombay & Greater Mumbai."
MUMBAI_LD = [
    {
        "@type": "Service",
        "name": "Electrical Contracting Services in Mumbai",
        "serviceType": "A-Class HT & LT Electrical Contracting",
        "description": MUMBAI_META,
        "provider": {"@id": SITE + "#business"},
        "areaServed": [
            "Mumbai",
            "Andheri MIDC",
            "Wadala",
            "Chembur",
            "Trombay",
            "Navi Mumbai",
            "Thane",
            "Raigad",
            "Maharashtra",
        ],
        "url": SITE + "electrical-contractor-in-mumbai.php",
    },
    faq_ld(MUMBAI_FAQ),
]


THANE_FAQ = [
    (
        "How do MSEDCL load sanctions work for factories and godowns in Thane and Bhiwandi?",
        "Thane district and Bhiwandi industrial/logistics parks fall under MSEDCL's Thane and Kalyan zones, largely fed at 22 kV. We handle online WSS filing, feasibility follow-up, demand note clearance, Electrical Inspector plan & charging approvals, and test report submission up to 5000 KVA.",
    ),
    (
        "What is the typical timeline for a warehouse or cold-storage HT connection in Bhiwandi?",
        "Once MIDC/gram-panchayat occupancy papers and your load estimate are ready, LT connections typically energise within a few weeks, while 22 kV HT substations take 6–12 weeks depending on MSEDCL bay/line work and parallel Electrical Inspector clearances.",
    ),
    (
        "How fast can your AMC team reach Wagle Estate, Ambernath or Dombivli MIDC for a fault?",
        "Because our Taloja MIDC workshop is 25–45 minutes from Wagle Estate, Rabale, Dombivli, Ambernath and Badlapur MIDC via the Shilphata and Thane-Belapur corridors, our AMC crew mobilises quickly with meggers, earth testers and spare switchgear.",
    ),
    (
        "Do you handle 22 kV substation upgrades and LT/APFC panels for running Thane plants?",
        "Yes. We build and retrofit PCC, MCC and detuned APFC panels, add transformers, and schedule shutdown changeovers over weekends or planned maintenance windows so production is not disrupted.",
    ),
]


def thane_body():
    return (
        band(render("thane", ext=EXT, registration=reg_table()))
        + f'<section class="band" style="padding-top:0"><div class="wrap" style="max-width:820px"><h2>Thane &amp; Bhiwandi electrical FAQs</h2>{faq_html(THANE_FAQ)}</div></section>'
    )


THANE_TITLE = "Top Electrical Contractor in Thane | HT/LT, Substations & AMC | Safeline Electricals"
THANE_META = "Govt. A-Class electrical contractor in Thane & Bhiwandi (MC-11434, est. 1997). MSEDCL load sanction, 22 kV substations, warehouse/cold-storage LT panels, earthing & AMC across Wagle Estate, Dombivli, Ambernath & Badlapur MIDC."
THANE_LD = [
    {
        "@type": "Service",
        "name": "Electrical Contracting Services in Thane & Bhiwandi",
        "serviceType": "A-Class HT & LT Electrical Contracting",
        "description": THANE_META,
        "provider": {"@id": SITE + "#business"},
        "areaServed": [
            "Thane",
            "Bhiwandi",
            "Wagle Estate",
            "Dombivli MIDC",
            "Ambernath MIDC",
            "Badlapur MIDC",
            "Maharashtra",
        ],
        "url": SITE + "electrical-contractor-in-thane.php",
    },
    faq_ld(THANE_FAQ),
]

RAIGAD_FAQ = [
    (
        "Do you handle flameproof (FLP) electrical installations for chemical & pharma units in Raigad?",
        "Yes. Chemical, petrochemical and bulk-drug plants across Taloja, Patalganga, Roha and Mahad MIDC require Zone-1/Zone-2 flameproof lighting, FLP junction boxes, motors and armoured cabling. We supply and install certified FLP fittings to statutory safety norms.",
    ),
    (
        "How are you positioned to serve Patalganga, Khopoli, Roha and Mahad MIDC?",
        "Our head office and store are located directly inside MIDC Taloja (Raigad/Navi Mumbai belt), giving us direct highway access via the Mumbai–Pune Expressway and NH-66 to Panvel, Patalganga, Khopoli, Roha and Mahad MIDC.",
    ),
    (
        "Why do Raigad industrial sites often need chemical earthing instead of conventional pipe pits?",
        "Rocky or lateritic soil around Panvel, Khopoli and Raigad hills can push earth resistance high during dry months. Chemical earthing with low-resistance backfill maintains stable, compliant earth values year-round for 22/33 kV substations and process plants.",
    ),
    (
        "Can Safeline execute overhead lines, RMUs and complete 22/33 kV substations in Raigad?",
        "Yes. We execute 22/11 kV RMUs, outdoor/indoor substations, overhead line works up to 33 kV, HT cable trenching & jointing, and Electrical Inspector charging approvals across Raigad district.",
    ),
]


def raigad_body():
    return (
        band(render("raigad", ext=EXT, registration=reg_table()))
        + f'<section class="band" style="padding-top:0"><div class="wrap" style="max-width:820px"><h2>Raigad, Panvel &amp; Patalganga FAQs</h2>{faq_html(RAIGAD_FAQ)}</div></section>'
    )


RAIGAD_TITLE = "Electrical Contractor in Raigad, Panvel & Patalganga MIDC | Safeline Electricals"
RAIGAD_META = "Taloja MIDC-based Govt. A-Class electrical contractor serving Panvel, Kalamboli, Patalganga, Khopoli, Roha & Mahad MIDC in Raigad. 22/33 kV substations, FLP lighting, chemical earthing, overhead lines & CEI approvals."
RAIGAD_LD = [
    {
        "@type": "Service",
        "name": "Electrical Contracting Services in Raigad & Panvel",
        "serviceType": "A-Class HT & LT Electrical Contracting",
        "description": RAIGAD_META,
        "provider": {"@id": SITE + "#business"},
        "areaServed": [
            "Raigad",
            "Panvel",
            "Taloja MIDC",
            "Patalganga MIDC",
            "Khopoli",
            "Roha MIDC",
            "Mahad MIDC",
            "Alibaug",
            "Maharashtra",
        ],
        "url": SITE + "electrical-contractor-in-raigad.php",
    },
    faq_ld(RAIGAD_FAQ),
]

MH_FAQ = [
    (
        "What project sizes and scopes does Safeline take up outside Mumbai & Navi Mumbai?",
        "Across Maharashtra, we focus on turnkey HT/LT industrial substations (up to 33 kV and 5000 KVA), multi-plant expansions, overhead/underground 33 kV line works, and government/PSU infrastructure tenders where full statutory licensing is required.",
    ),
    (
        "What does PWD Class 'A' (Unlimited Value) registration mean for government & PSU tenders?",
        "Our Maharashtra PWD Class 'A' electrical registration qualifies Safeline Electricals to bid for and execute state public works and PSU electrical contracts without an upper tender value cap, backed by ₹1 crore bank solvency and PF/ESIC compliance.",
    ),
    (
        "How do you handle material supply and site mobilisation in Pune, Nashik or Nagpur?",
        "We source CPRI/type-tested transformers, RMUs, HT/LT cables and fabricated panels directly from approved manufacturers for site delivery, deploy our licensed supervisors and testing instruments, and coordinate with the local MSEDCL circle and regional Electrical Inspector.",
    ),
    (
        "Can you execute civil and mechanical scope alongside electrical works on turnkey sites?",
        "Yes. In addition to core HT/LT electrical execution, we undertake selective substation civil foundations, cable trenching, pole/mast erection, and allied mechanical works so the client deals with a single accountable contractor.",
    ),
]


def maharashtra_body():
    return (
        band(render("maharashtra", ext=EXT, registration=reg_table()))
        + f'<section class="band" style="padding-top:0"><div class="wrap" style="max-width:820px"><h2>Maharashtra turnkey &amp; tender FAQs</h2>{faq_html(MH_FAQ)}</div></section>'
    )


MH_TITLE = "A-Class Electrical Contractor in Maharashtra | Turnkey HT/LT & 33 kV | Safeline Electricals"
MH_META = "PWD Class A (Unlimited Value) & Govt. A-Class electrical contractor in Maharashtra (MC-11434, est. 1997). Turnkey 33 kV substations, overhead lines, MSEDCL & CEI approvals across Pune, Nashik, Aurangabad, Nagpur, Kolhapur & MMR."
MH_LD = [
    {
        "@type": "Service",
        "name": "Turnkey Electrical Contracting Services Across Maharashtra",
        "serviceType": "PWD Class A & Govt. A-Class Turnkey HT/LT Contracting",
        "description": MH_META,
        "provider": {"@id": SITE + "#business"},
        "areaServed": [
            "Maharashtra",
            "Pune",
            "Nashik",
            "Chhatrapati Sambhajinagar",
            "Aurangabad",
            "Nagpur",
            "Kolhapur",
            "Mumbai",
            "Navi Mumbai",
            "Thane",
            "Raigad",
        ],
        "url": SITE + "electrical-contractor-in-maharashtra.php",
    },
    faq_ld(MH_FAQ),
]
