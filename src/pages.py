from content import load_guides

UPDATED = "1 December 2026"

# ---------------------------------------------------------------- clients
GOV = [("Indian Oil Corporation Ltd.", "Taloja, Vashi, Turbhe, Wadala"), ("Mahanagar Gas Ltd. (MGL)", ""), ("MIDC", "Ambarnath & Alibaug divisions"),
       ("Steel Authority of India Ltd.", "Kalamboli"), ("Central Warehousing Corporation", "Dronagiri, Kalamboli"),
       ("Maharashtra State Warehousing Corporation", "Taloja"), ("Indian Institute of Geomagnetism", "Navi Mumbai, Alibaug"),
       ("Police Headquarters", "Kalamboli")]
PVT = [("Asian Paints", ""), ("Exide Industries", ""), ("Deepak Fertilizers & Petrochemicals", ""), ("Lubrizol India", ""),
       ("Hikal", ""), ("Rohm and Haas India", ""), ("Bombay Breweries", ""), ("Tatsuno India", ""), ("Namco Industries", "Khopoli"),
       ("Omiya India", ""), ("Technova Imaging Systems", ""), ("Bhushan Steel", ""), ("Powerika", ""), ("M J Biopharmaceuticals", "")]

# ---------------------------------------------------------------- tools & plant (from the old tools.png)
TOOLS = [("Air compressor", 1, "No"), ("Allen key sets", 3, "Set"), ("Aluminium ladder", 1, "No"),
         ("Aluminium tower ladder, 12 m height", 1, "No"), ("Bench vice", 2, "No"), ("Blower", 5, "No"),
         ("Cable jacks, 5 ton", 1, "Pair"), ("Cable lug crimping tool, up to 400 sq mm", 2, "No"), ("Concrete breaker", 1, "No"),
         ("Concrete mixer", 1, "No"), ("Conduit die set", 2, "Set"), ("Continuity tester", 5, "No"), ("Earth tester", 3, "No"),
         ("File set", 3, "No"), ("Gas cutting set", 2, "Set"), ("Grinder machine", 1, "No"), ("Hammers / mallets / chisels", 10, "No"),
         ("Electric hand drill machine", 5, "No"), ("Megger (insulation tester)", 5, "No"), ("Multimeter", 7, "No"),
         ("Pipe vice", 2, "No"), ("Pipe wrenches", 5, "No"), ("Safety equipment – PPE (as per requirement)", 2, "Set"),
         ("Single-phase welding machine", 2, "No"), ("Soldering irons", 2, "No"), ("Spirit level", 2, "No"),
         ("Tong tester (clamp meter)", 10, "No"), ("Tool set (spanners & screwdrivers)", 6, "Set"),
         ("Two-phase welding machine", 3, "No"), ("Vibrator", 1, "No"), ("Water pump", 1, "No")]

# ---------------------------------------------------------------- products (from the old product.php)
PRODUCTS = [
    {
        "key": "distribution",
        "title": "Transformers & substations",
        "image": "distribution.jpg",
        "alt": "Indoor distribution transformer",
        "products": [
            ("Dry-type and oil-cooled transformers", "transformer-installation-navi-mumbai"),
            ("Compact and package substations (CSS / PSS)", "electrical-substation-installation-navi-mumbai"),
        ],
        "credit": (
            "https://commons.wikimedia.org/wiki/File:11-Transformateur_%C3%A9lectrique_et_cellules_de_20_kV.jpg",
            "Cjp24",
            "https://creativecommons.org/licenses/by-sa/4.0/",
            "CC BY-SA 4.0",
        ),
    },
    {
        "key": "switchgear",
        "title": "HT switchgear & protection",
        "image": "switchgear.jpg",
        "alt": "Medium-voltage switchgear bays",
        "products": [
            ("Vacuum circuit breaker (VCB) panels", None),
            ("22/11 kV RMU (ring main unit)", "22-11-kv-rmu"),
            ("Kiosk – HT metering unit", "kiosk"),
            ("DO fuses", None),
            ("Lightning arresters", None),
            ("GOD – gang operated disconnector", None),
        ],
        "credit": (
            "https://commons.wikimedia.org/wiki/File:Netzstation_Schaltanlage.jpg",
            "MdE",
            "https://creativecommons.org/licenses/by-sa/3.0/",
            "CC BY-SA 3.0",
        ),
    },
    {
        "key": "panels",
        "title": "LT panels & motor control",
        "image": "panels.jpg",
        "alt": "Distribution switchboard",
        "products": [
            ("LT distribution panels", "lt-panels-supplying-navi-mumbai"),
            ("PCC and MCC panels", None),
            ("Air circuit breaker (ACB) panels", None),
            ("APFC panels", None),
            ("Variable frequency drive (VFD) panels", None),
            ("Industrial feeder pillars", None),
        ],
        "credit": (
            "https://commons.wikimedia.org/wiki/File%3AReliagear_Switchboard.jpg",
            "Porteaux",
            "https://creativecommons.org/licenses/by-sa/4.0/",
            "CC BY-SA 4.0",
        ),
    },
    {
        "key": "cables",
        "title": "Power cables & accessories",
        "image": "cables.jpg",
        "alt": "Power cable cross-section",
        "products": [
            ("HT / LT cable up to 33 kV", "ht-lt-cable-upto-33kv"),
            ("HT joint & termination kits", "ht-joint-kit"),
            ("Cable trays", "cable-tray-laying-installation-in-navi-mumbai"),
            ("Bus ducts and busbar trunking", None),
        ],
        "credit": (
            "https://commons.wikimedia.org/wiki/File%3APower-cable_hg.jpg",
            "Hannes Grobe",
            "https://creativecommons.org/licenses/by-sa/3.0/",
            "CC BY-SA 3.0",
        ),
    },
    {
        "key": "backup",
        "title": "DG sets & backup power",
        "image": "backup.jpg",
        "alt": "Enclosed diesel generator",
        "products": [("Diesel generator sets", "dg-set"), ("Industrial UPS systems", None)],
        "credit": (
            "https://commons.wikimedia.org/wiki/File%3AKirloskar_-_Silent_Diesel_Generator_Set_-_Mathura_2013-02-24_6663.JPG",
            "Biswarup Ganguly",
            "https://creativecommons.org/licenses/by/3.0/",
            "CC BY 3.0",
        ),
    },
    {
        "key": "industrial",
        "title": "Industrial lighting",
        "image": "industrial.jpg",
        "alt": "LED high bay fittings",
        "products": [
            ("High bay light fittings", None),
            ("Flameproof (FLP) light fittings", None),
            ("Flameproof weatherproof LED well-glass fittings", None),
        ],
        "credit": (
            "https://commons.wikimedia.org/wiki/File:Dialight_LED_DuroSite_LED_HighBay_industrieller_Hallenstrahler.jpeg",
            "Martin Dreyer",
            "https://creativecommons.org/licenses/by-sa/3.0/de/",
            "CC BY-SA 3.0 DE",
        ),
    },
    {
        "key": "street",
        "title": "Street & high-mast lighting",
        "image": "street.jpg",
        "alt": "High-mast floodlights",
        "products": [
            ("Street light fixtures", "street-light-pole-light-installation-navi-mumbai"),
            ("High mast lighting", "high-mast-lighting"),
        ],
        "credit": (
            "https://commons.wikimedia.org/wiki/File:High_mast_lamp.jpg",
            "Nikhilb239",
            "https://creativecommons.org/licenses/by-sa/4.0/",
            "CC BY-SA 4.0",
        ),
    },
    {
        "key": "poles",
        "title": "Poles & steel structures",
        "image": "poles.jpg",
        "alt": "Steel lattice tower",
        "products": [
            ("Street light poles", "street-light-pole-light-installation-navi-mumbai"),
            ("RSJ poles", "overhead-line-works"),
            ("Steel support structures", None),
        ],
        "credit": (
            "https://commons.wikimedia.org/wiki/File%3A66KV_Tower_Siddartha_Nagar_Mysore_May23_A7C_04943.jpg",
            "Timothy A. Gonsalves",
            "https://creativecommons.org/licenses/by-sa/4.0/",
            "CC BY-SA 4.0",
        ),
    },
    {
        "key": "earthing",
        "title": "Earthing & lightning protection",
        "image": "earthing.png",
        "alt": "Copper-bonded earth rods",
        "products": [
            ("Chemical earthing", "earthing-system-installation-navi-mumbai"),
            ("Lightning protection systems", None),
        ],
        "credit": (
            "https://commons.wikimedia.org/wiki/File:Copper_Bonded_Earth_Rods.png",
            "RakeshSGP",
            "https://creativecommons.org/publicdomain/zero/1.0/",
            "CC0",
        ),
    },
]

# ---------------------------------------------------------------- guides
# Each guide: slug, title, meta, h1, intro, date, minutes, sections [(h2, html)], sources [(title, url)]
# Topic tag shown on the guide cards (blog.php and the homepage band).
# Keep to this short list so the cards stay scannable; anything missing falls back to "Guide".

GUIDES, GUIDE_TAGS = load_guides()
OLD_REDIRECTS = {
 "index.html": "",
 "amc-electrical-contractors-navi-mumbai": "amc-electrical-contractors-navi-mumbai.php",
 "high-mast-lighting-solutions.php": "high-mast-lighting.php", "projects.php": "clients.php", "demo.php": "", "default.php": "",
 "chart.php": "profile.php", "certificates.php": "statuary.php", "links.php": "services.php", "index-2.html": "",
 "amc-electrical-contractors-navi-mumbai-2.php": "amc-electrical-contractors-navi-mumbai.php",
 "government-licensed-electrical-contractor.php": "statuary.php", "electrical-contractor.php": "",
 "truck-mounted-boom-lift-rental-service.php": "truck-mounted-boom-lift-rental-service-for-industrial.php",
 "annual-maintenance-contracts-for-electrical-equipment-installation.php": "amc-electrical-contractors-navi-mumbai.php",
 "annual-maintenance-contracts-for-electrical-work.php": "amc-electrical-contractors-navi-mumbai.php",
 "amc-electrical-services.php": "amc-electrical-contractors-navi-mumbai.php",
 "amc-electrical-installation.php": "amc-electrical-contractors-navi-mumbai.php",
 "earthing-system-services.php": "earthing-system-installation-navi-mumbai.php",
 "earthing-pit-installation.php": "earthing-system-installation-navi-mumbai.php",
 "earthing-pit-construction.php": "earthing-system-installation-navi-mumbai.php",
 "chemical-earthing-installation.php": "earthing-system-installation-navi-mumbai.php",
 "earthing-pit-installation-in-navi-mumbai.php": "earthing-system-installation-navi-mumbai.php",
 "earthing-pit-installation-in-thane.php": "earthing-system-installation-navi-mumbai.php",
 "earthing-pit-installation-in-mumbai.php": "earthing-system-installation-navi-mumbai.php",
 "earthing-pit-installation-in-taloja-panvel-raigad.php": "earthing-system-installation-navi-mumbai.php",
 "electrical-liasoning-services.php": "liasoning-work-MSEDCL-PWD-navi-mumbai.php",
 "liasoning-services-with-msedcl-and-pwd.php": "liasoning-work-MSEDCL-PWD-navi-mumbai.php",
 "power-sanction-from-msedcl.php": "msedcl-load-sanction-navi-mumbai.php",
 "ht-metering-unit-installation.php": "kiosk.php", "rmu-installation.php": "22-11-kv-rmu.php",
 "ht-panel-installation.php": "electrical-substation-installation-navi-mumbai.php",
 "ht-joint-kit-installation.php": "ht-joint-kit.php",
 "ht-overhead-line-erection.php": "overhead-line-works.php", "ht-overhead-line-installation.php": "overhead-line-works.php",
 "ht-cable-upto-33kv-installation.php": "ht-lt-cable-upto-33kv.php", "lt-cable-laying-work.php": "ht-lt-cable-upto-33kv.php",
 "lt-installation-service-in-india.php": "services.php", "electrical-control-panel-installation.php": "lt-panels-supplying-navi-mumbai.php",
 "high-mast-lighting-contractors.php": "high-mast-lighting.php", "high-mast-lighting-erection-and-maintenance.php": "high-mast-lighting.php",
 "street-light-pole-installation.php": "street-light-pole-light-installation-navi-mumbai.php",
 "light-fixture-installation.php": "product.php",
 "transforer-installation.php": "transformer-installation-navi-mumbai.php", "transforer-supplier.php": "transformer-installation-navi-mumbai.php",
}
