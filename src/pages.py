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
 ("Lighting", [("Street light fixtures", "street-light-pole-light-installation-navi-mumbai"), ("High bay light fittings", None),
               ("Flameproof (FLP) light fittings", None), ("Flameproof weatherproof LED well-glass fittings", None),
               ("High mast lighting", "high-mast-lighting")]),
 ("HT switchgear & protection", [("22/11 kV RMU (ring main unit)", "22-11-kv-rmu"), ("Kiosk – HT metering unit", "kiosk"),
               ("HT joint & termination kits", "ht-joint-kit"), ("DO fuses", None), ("Lightning arresters", None),
               ("GOD – gang operated disconnector", None)]),
 ("Power distribution", [("Transformers", "transformer-installation-navi-mumbai"), ("L.T. panels", "lt-panels-supplying-navi-mumbai"),
               ("DG sets", "dg-set"), ("HT / LT cable up to 33 kV", "ht-lt-cable-upto-33kv"),
               ("Cable trays", "cable-tray-laying-installation-in-navi-mumbai")]),
 ("Poles, structures & earthing", [("Street light poles", "street-light-pole-light-installation-navi-mumbai"), ("RSJ poles", "overhead-line-works"),
               ("Chemical earthing", "earthing-system-installation-navi-mumbai")]),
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

# ---------------------------------------------------------------- photo gallery (licensed Adobe Stock, from the Safeline Drive folder)
GALLERY = [("transformer-yard","Transformer substation"),("substation-yard","Substation yard"),("switchgear","Switchgear panels"),
           ("ht-substation-equipment","HT substation & switchgear"),("hv-switchgear-yard.jpg","High-voltage switchgear yard"),
           ("outdoor-transformer-unit.jpg","Outdoor substation transformer"),("electrical-switchgear-bay.jpg","Electrical switchgear bay"),
           ("electrical-panel.jpg","Industrial electrical panel"),("overhead-line-worker.jpg","Overhead line works"),
           ("boom-lift-lighting-service.jpg","Boom lift lighting maintenance"),("high-mast-lamp.jpg","High mast lighting"),
           ("solar-plant","Solar plant"),("engineers-drawings","Engineers reviewing drawings"),("site-survey","Site survey"),
           ("engineering-team","Engineering team"),("site-team","Site team at work"),("concrete-work","Concrete work"),
           ("pipeline-welding","Pipeline welding"),("pipeline-welding-2","Welding on site"),("pipeline-laying","Pipeline laying"),
           ("road-survey","Survey on road works"),("road-works","Road works"),("road-works-2","Road construction"),
           ("road-works-3","Road surfacing"),("road-works-4","Highway works")]
