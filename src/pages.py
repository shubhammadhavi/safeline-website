# Content for the company pages, guides, privacy policy and 404.
# Pages keep the old site's URLs (profile.php, contact.php, ...) so links and rankings carry over.

# ---------------------------------------------------------------- settings
# Google Tag Manager container already used on the live site. Set to "" to turn tracking off.
GTM_ID = "GTM-PLWTPGRV"
# Google Search Console HTML-tag verification code (the content="..." value). Leave "" if verified another way.
GSC_VERIFY = ""

# Google Ads tag that the live site loads on every page.
ADS_ID = "AW-17047299447"
ADS_CONVERSION = "AW-17047299447/xde1CMLT-8caEPfK5MA_"
# "pageview" = fire the conversion on every page load, exactly like the old site (counts every visit as a "Purchase").
# "leads"    = fire it only on real enquiries: form sent, phone click, WhatsApp click.
ADS_CONVERSION_MODE = "pageview"

# Homepage keeps the live site's title, H1 and description (it ranks for "electrical contractor navi mumbai").
HOME_TITLE = "Electrical Contractor in Navi Mumbai | Safeline Electricals"
HOME_H1 = "Safeline Electrical Contractor in Navi Mumbai"
HOME_META = "Safeline Electricals is a licensed electrical contractor in Navi Mumbai offering electrical AMC, substation work, HT/LT systems, earthing, LT panels and industrial electrical services."

UPDATED = "1 December 2026"

# ---------------------------------------------------------------- clients
GOV = [("Indian Oil Corporation Ltd.", "Taloja, Vashi, Turbhe, Wadala"), ("MIDC", "Ambarnath & Alibaug divisions"),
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
GUIDES = [
dict(slug="guide-msedcl-new-connection-load-sanction",
 date="1 December 2026",
 title="MSEDCL New Connection & Load Sanction: Step-by-Step Guide for Industries | Safeline Electricals",
 meta="How an industrial unit in Maharashtra gets a new MSEDCL connection or more sanctioned load: estimating load, HT vs LT, applying online, documents, infrastructure, inspection and charging.",
 h1="MSEDCL new connection and load sanction: a step-by-step guide for industries",
 short="What happens between deciding you need power and the meter being charged.",
 intro="Setting up a new unit, or adding machines to an existing one? This guide walks through how an industrial new connection or load enhancement with MSEDCL usually works, and what you can prepare to avoid delays.",
 minutes=6,
 sections=[
  ("Key terms", """<ul>
<li><b>Contract demand</b> – MSEDCL's Conditions of Supply define it as the demand in kW or kVA mutually agreed between MSEDCL and the consumer in the agreement. It is the figure your connection is sanctioned for.</li>
<li><b>Sanctioned load</b> – the connected load MSEDCL has approved for your premises.</li>
<li><b>LT and HT</b> – low-tension supply (230/415 V) versus high-tension supply at 11 kV, 22 kV or 33 kV. Which one you get depends mainly on your contract demand – see <a href="{u:guide-ht-vs-lt-connection}">HT or LT connection: which one do you need?</a></li>
</ul>"""),
  ("Step 1: Estimate your load", """<p>List every machine, motor, compressor, lighting circuit and AC unit you will run, with its rating. Add a realistic allowance for how much runs at the same time and for growth over the next few years. Asking for far more than you need raises fixed charges; asking for too little means applying again later.</p>
<p>Our <a href="load-calculator{x}">load and transformer size calculator</a> gives a first estimate in kVA that you can take into the application.</p>"""),
  ("Step 2: Confirm the supply voltage", """<p>Your contract demand decides whether supply is given at LT or at 11, 22 or 33 kV. An HT connection also means your premises need a substation – a transformer, HT metering, switchgear and earthing – so the voltage decision shapes the cost and timeline of the whole project.</p>"""),
  ("Step 3: Apply online", """<p>MSEDCL accepts new connection applications online through its consumer web self-service portal, where you can also track the status of the request. Keep the application number for follow-ups.</p>"""),
  ("Step 4: Keep the documents ready", """<p>MSEDCL has simplified the documents for industrial applicants. Its 2019 instruction to field officers reduced the uploads for industrial power supply to two: <b>proof of ownership</b> of the premises and the <b>industrial registration / DIC certificate</b>.</p>
<p>Document lists change from time to time, so check the current list on the portal when you apply. It also helps to keep the site plan, single-line diagram and electrical drawings ready – they are needed later for approvals.</p>"""),
  ("Step 5: Infrastructure and estimate", """<p>MSEDCL checks technical feasibility – which feeder and substation can supply you – and decides what network work is needed. Its revised guidelines for new connections (2025) also set standards for this work; for example, 11/22/33 kV cables of 300 sq mm, with 95 sq mm cable allowed from the ring main unit or isolator to the distribution transformer.</p>
<p>Inside your premises, the transformer, HT metering kiosk, RMU, cabling and earthing are installed by a licensed electrical contractor.</p>"""),
  ("Step 6: Inspection, testing and charging", """<p>Before supply is released, the installation is tested and the work completion report and test certificates are submitted. HT installations need approval from the PWD Electrical Inspector. After approvals, the meter is installed and the transformer is charged.</p>"""),
  ("How long does it take?", """<p>MERC's Standards of Performance regulations set time limits for releasing connections, but the real timeline depends mostly on how quickly the network work, your internal installation and the approvals are completed. Starting the electrical work and the paperwork together saves the most time.</p>"""),
  ("How Safeline Electricals can help", """<p>We handle <a href="{u:msedcl-load-sanction-navi-mumbai}">MSEDCL new connections and load sanction</a> for HT and LT consumers up to 5000 KVA, build the <a href="{u:electrical-substation-installation-navi-mumbai}">substation</a>, and obtain the <a href="{u:electrical-inspector-approval-navi-mumbai}">Electrical Inspector approval</a> – from estimate to transformer charging.</p>"""),
 ],
 sources=[("MSEDCL Conditions of Supply (definition of contract demand)", "https://www.mahadiscom.in/wp-content/uploads/2018/08/CoS_MSEDCL_2010.pdf"),
          ("MSEDCL Commercial Circular 187 – online new connection through the WSS portal", "https://www.mahadiscom.in/consumer/wp-content/uploads/2018/03/Comm_Cir_187.pdf"),
          ("MSEDCL letter (Jan 2019) – documents for industrial power supply reduced to two", "https://www.mahadiscom.in/consumer/wp-content/uploads/2019/01/2019.01.15_1396_Online-NSC-Industrial_All-Field-Officers-Leter.pdf"),
          ("MSEDCL supplementary revised guidelines for new connection (2025)", "https://www.mahadiscom.in/wp-content/uploads/2026/07/Circular_Supplementary_Revised-Guidelines-for-New-Conection_14792_13052025.pdf")]),

dict(slug="guide-ht-vs-lt-connection",
 date="1 December 2026",
 title="HT or LT Connection: Which One Does Your Plant Need? | Safeline Electricals",
 meta="LT vs HT electricity connection in Maharashtra: supply voltages, MSEDCL contract demand limits for 11, 22 and 33 kV, what an HT connection needs on site, and how tariffs differ.",
 h1="HT or LT connection: which one does your plant need?",
 short="How contract demand decides between LT and 11, 22 or 33 kV supply.",
 intro="The supply voltage you get is mostly decided by how much power you need. This guide explains the difference between LT and HT supply, the limits MSEDCL uses, and what an HT connection means for your site.",
 minutes=5,
 sections=[
  ("LT and HT in plain words", """<p><b>LT (low tension)</b> supply is the 230 V single-phase / 415 V three-phase supply most shops, offices and small units use. The meter and your main switch are fed straight from MSEDCL's distribution transformer.</p>
<p><b>HT (high tension)</b> supply is three-phase at <b>11 kV, 22 kV or 33 kV</b>. You take power at high voltage and step it down in your own substation. Supply at 66 kV and above is called EHV/EHT.</p>"""),
  ("What decides the voltage: contract demand", """<p>MSEDCL fixes the supply voltage from your contract demand in kVA. The limits it published from MERC's Standards of Performance Regulations, 2014 were:</p>
<table class="spec"><thead><tr><th>Supply voltage</th><th>Contract demand</th></tr></thead>
<tr><td>11 kV</td><td>Above 187 kVA, up to 3,000 kVA</td></tr>
<tr><td>22 kV</td><td>Above 3,000 kVA, up to 7,500 kVA</td></tr>
<tr><td>33 kV</td><td>Above 7,500 kVA, up to 10,000 kVA</td></tr>
<tr><td>EHV (66 kV and above)</td><td>Above the 22 kV / 33 kV limits</td></tr></table>
<p>Loads below the 11 kV threshold are normally supplied at LT. Limits are revised from time to time, so the voltage is confirmed when MSEDCL assesses your application.</p>
<p><b>Local note:</b> in some MSEDCL circles – including Thane, Kalyan, Vasai, Palghar and Pen – the network is 22 kV rather than 33 kV, which affects how larger loads are supplied in these areas.</p>"""),
  ("What an HT connection needs on your site", """<ul>
<li>A <a href="{u:electrical-substation-installation-navi-mumbai}">substation</a> with a <a href="{u:transformer-installation-navi-mumbai}">transformer</a> sized for your load</li>
<li><a href="{u:kiosk}">HT metering kiosk</a> and switchgear such as an <a href="{u:22-11-kv-rmu}">RMU</a> or VCB panel</li>
<li><a href="{u:ht-lt-cable-upto-33kv}">HT cabling</a> with proper <a href="{u:ht-joint-kit}">joints and terminations</a></li>
<li>A tested <a href="{u:earthing-system-installation-navi-mumbai}">earthing system</a></li>
<li>Electrical Inspector approval before charging, and regular <a href="{u:amc-electrical-contractors-navi-mumbai}">maintenance</a> afterwards</li></ul>"""),
  ("How the cost differs", """<p>HT consumers pay a demand charge per kVA of contract demand plus energy charges, and MERC sets separate tariffs for supply at 11/22 kV, 33 kV and EHV. Higher-voltage supply also has lower losses – MSEDCL's 2018-19 open-access schedule, for example, applied wheeling losses of 6% at 33 kV and 9% at 11 kV, against 12% at LT.</p>
<p>The trade-off: an HT connection needs a larger up-front investment in the substation and its upkeep. For loads close to the threshold, compare the total cost over several years, not just the tariff.</p>"""),
  ("Not sure where your plant falls?", """<p>Start with our <a href="load-calculator{x}">load calculator</a>, then <a href="#contact">send us the estimate</a>. Our engineer will confirm the likely supply voltage and what your site will need.</p>"""),
 ],
 sources=[("MSEDCL guidelines – contract demand limits by voltage (MERC SoP Regulations, 2014)", "https://www.mahadiscom.in/consumer/wp-content/uploads/2019/09/Guidelines-Non-SoP.pdf"),
          ("MSEDCL Commercial Circular 311 – 22 kV network circles and wheeling losses", "https://www.mahadiscom.in/consumer/wp-content/uploads/2018/10/Comm_Cir_311.pdf"),
          ("MERC press release – voltage-based HT tariffs", "https://merc.gov.in/wp-content/uploads/2022/07/Press-Release-MSEDCL-Tariff-Order-English-03112016.pdf")]),

dict(slug="guide-earthing-testing",
 date="1 December 2026",
 title="Earthing Testing for Factories: Why, When and What to Check | Safeline Electricals",
 meta="Why earthing systems need regular testing, which rules apply in India (CEA Safety Regulations 2023, IS 3043), what is measured, when to test and the warning signs of a failing earth.",
 h1="Earthing testing for factories: why, when and what to check",
 short="What gets measured, how often to test, and warning signs.",
 intro="An earthing system cannot be checked by looking at it. Pits corrode, joints loosen and soil dries out, so the only way to know your earthing still protects people and equipment is to test it.",
 minutes=4,
 sections=[
  ("Why earthing matters", """<p>Earthing gives fault current a safe, low-resistance path to the ground so that protective devices trip quickly and exposed metal parts do not become live. A poor earth can mean electric shock risk, equipment damage, nuisance tripping and failed audits or insurance inspections.</p>"""),
  ("Which rules apply", """<p>In India, electrical safety is governed by the <b>Central Electricity Authority (Measures relating to Safety and Electric Supply) Regulations, 2023</b>, which replaced the 2010 regulations. The code of practice for earthing is <b>IS 3043</b>, revised in 2018; BIS has drafted a further revision to align it with the 2023 regulations, adding guidance on measuring touch and step voltages and the continuity resistance of protective conductors.</p>"""),
  ("What gets tested", """<ul>
<li><b>Earth electrode resistance</b> of each pit, measured with an earth tester</li>
<li><b>Continuity</b> of earthing conductors and bonding between equipment and the earth bus</li>
<li><b>Connections</b> at transformer neutrals, panels, motors and structures – tight, corrosion-free and correctly sized</li>
<li><b>Touch and step voltages</b> at substations, where required</li></ul>"""),
  ("When to test", """<ul>
<li>After a new installation, and after any modification or expansion</li>
<li>Periodically, as part of your inspection and maintenance schedule – many industrial sites test at least once a year</li>
<li>In the dry season, when soil is driest and resistance is at its highest, so the reading reflects the worst case</li>
<li>After a lightning strike, a major fault or flooding</li></ul>"""),
  ("Warning signs of a failing earth", """<ul>
<li>Mild shocks from metal enclosures or machine bodies</li>
<li>Frequent unexplained tripping of earth-leakage devices</li>
<li>Damaged or missing earth pit covers, corroded strips or loose connections</li>
<li>Electronic equipment failing more often than expected</li></ul>"""),
  ("How Safeline Electricals can help", """<p>We install plate, pipe, rod, strip and <a href="{u:earthing-system-installation-navi-mumbai}">chemical earthing</a>, test existing systems with our own earth testers and meggers, and cover earthing under our <a href="{u:amc-electrical-contractors-navi-mumbai}">electrical AMC</a>.</p>"""),
 ],
 sources=[("CEA (Measures relating to Safety and Electric Supply) Regulations, 2023", "https://kseb.in/uploads/Downloadtemsuppy/Central%20Electricity%20Authority%20(Measures%20relating%20to%20Safety%20and%20Electric%20Supply)%20Regulations,%202023-1699594973944568556.pdf"),
          ("BIS draft revision of IS 3043 (earthing code of practice)", "https://services.bis.gov.in/tmp/PETD25426877_02112024_1.pdf")]),

dict(slug="guide-electrical-inspector-approval-maharashtra",
 date="6 December 2026",
 title="Electrical Inspector Approval in Maharashtra: Plan Approval & Charging Permission | Safeline Electricals",
 meta="How Electrical Inspector approval works in Maharashtra: plan approval before building, charging permission after installation, CEA Regulations 2023, timelines and common delays.",
 h1="Electrical Inspector approval in Maharashtra: plan approval and charging permission explained",
 short="The two separate approvals, what each one needs, and where projects usually lose weeks.",
 intro="Your substation is built and the transformer is on site, but supply cannot be released until the Electrical Inspector says so. This guide explains the two separate approvals, what each one needs, and where projects usually lose weeks.",
 minutes=7,
 sections=[
  ("The one thing most people get wrong", """<p>Electrical Inspector approval is not a single clearance. It is <b>two separate applications at two different stages</b>, and the second one cannot be made until the first is granted. The Maharashtra inspectorate lists them separately as <b>plan approval of electrical installation</b> and <b>permission for charging of electrical installation</b>.</p>
<p>Projects get delayed because the owner treats it as one step at the end. By then the installation is already built — and if it was built to a layout the Inspector would not have approved, the changes are expensive.</p>"""),
  ("Who needs Inspector approval", """<ul>
<li><b>Installations above the notified voltage</b> — under Regulation 45 of the CEA (Measures relating to Safety and Electric Supply) Regulations, 2023, such an installation must be inspected and tested by the Electrical Inspector before supply commences, and again before supply recommences after a shutdown of six months or more.</li>
<li><b>HT consumers taking supply from MSEDCL</b> — MSEDCL's Conditions of Supply require every HT consumer to produce and submit the concerned Electrical Inspector's approval of the HT installation. MSEDCL connects the installation only after that approval or test certificate is produced.</li>
<li><b>Buildings over 15 metres in height</b> — the inspectorate states that approval must be obtained before supply commences to a building taller than 15 m.</li>
<li><b>Generating sets</b> — DG sets have their own plan approval and energisation applications.</li></ul>
<p>High-voltage installations above 650 V fall under Chapter VI of the 2023 Regulations, which covers Inspector approval along with segregation, transformer protection, pole-type substations and pressure testing. Whether your supply is HT or LT decides most of this — see <a href="{u:guide-ht-vs-lt-connection}">HT or LT connection: which one does your plant need?</a></p>"""),
  ("Stage 1: plan approval, before you build", """<p>You submit the proposed installation on paper first: site plan, single-line diagram, equipment ratings, earthing layout and protection scheme, signed by a licensed electrical contractor. The Inspector either approves the plan or raises objections — the inspectorate's own procedure note says objections on a submitted plan are to be conveyed within a week, and that a plan resubmitted after compliance is then to be approved.</p>
<p>Do this before procurement if you can. An objection to a transformer location or a clearance is cheap to fix on a drawing and expensive to fix in concrete.</p>"""),
  ("Stage 2: build the installation", """<p>The transformer, HT metering kiosk, RMU, switchgear, cabling and earthing are installed to the approved plan by a licensed contractor. Keep every certificate as it arrives — factory type and routine test reports for each item of equipment, transformer oil test results, and CT, PT and meter test reports. The Inspector's report format for installations above 650 V asks specifically whether the required type and routine factory tests were done, so a missing certificate stalls the inspection.</p>"""),
  ("Stage 3: apply for charging permission", """<p>Once the work is complete, the application for charging permission goes in online, with the test reports from the licensed electrical contractor, and the prescribed fees are paid through the state portal. The inspectorate checks the technical details in the application, and when they are in order, conveys an inspection date to the applicant.</p>"""),
  ("Stage 4: inspection, defects and charging", """<p>The Inspector visits and tests the installation. If it is found to be installed as per the regulations and standards, charging permission is issued. If not, a defect list is given, and permission follows once the defects are removed and compliance is submitted.</p>
<p>Expect the defect list. Treat it as normal rather than as a failure — the question that decides your timeline is how fast compliance goes back.</p>"""),
  ("If your installation is at or below the notified voltage", """<p>Regulation 45 also provides a self-certification route. At or below the notified voltage, the installation is inspected, tested and self-certified by the owner, and the report is filed with the Electrical Inspector in the prescribed form — it counts as received if it is not acknowledged within three working days. The owner may still choose to have the Inspector inspect instead.</p>"""),
  ("Additions and alterations count too", """<p>Adding a second transformer, raising capacity, or changing switchgear is not a free extension of the original approval. Under Regulation 45, an addition or alteration must not be connected until it has been approved in writing by the Inspector, or self-certified where that route applies. This is the one that catches running factories mid-expansion.</p>"""),
  ("How long does it take?", """<p>Maharashtra lists both services under its Right to Service notification with a <b>30-day</b> limit, with appeals to the Superintending Engineer and the Chief Electrical Inspector. In practice the statutory clock is rarely the constraint. What sets the real date is how complete your first submission was, how quickly test certificates were collected during construction, and how fast the defect compliance goes back.</p>"""),
  ("Where projects actually lose time", """<ul>
<li>Plan submitted after the installation was built, so objections mean rework.</li>
<li>A missing factory or oil test certificate for one item of equipment.</li>
<li>Earthing done to no measured value — see <a href="{u:guide-earthing-testing}">earthing testing for factories</a>.</li>
<li>Drawings that do not match what was actually installed on site.</li>
<li>Running the MSEDCL application and the Inspector application one after the other instead of together.</li></ul>"""),
  ("How Safeline Electricals helps", """<p>We handle <a href="{u:electrical-inspector-approval-navi-mumbai}">Electrical Inspector approval</a> as part of the work rather than as paperwork at the end — drawings and plan approval first, then the <a href="{u:electrical-substation-installation-navi-mumbai}">substation</a>, <a href="{u:transformer-installation-navi-mumbai}">transformer</a> and <a href="{u:earthing-system-installation-navi-mumbai}">earthing</a> built to the approved plan, test certificates collected as we go, and the charging permission and <a href="{u:liasoning-work-MSEDCL-PWD-navi-mumbai}">MSEDCL liaisoning</a> run in parallel so the two approvals do not queue behind each other.</p>
<p><b>Need this cleared for your site?</b> Tell our engineer where your installation stands — drawings, built, or waiting on a defect list.</p>
<p><i>This guide is general information. Regulations, forms, fees and the notified voltage for the state change from time to time — confirm current requirements with the Electrical Inspectorate before you apply.</i></p>"""),
 ],
 sources=[("CEA (Measures relating to Safety and Electric Supply) Regulations, 2023 — Regulation 45 and Chapter VI", "https://cea.nic.in/wp-content/uploads/page/2025/09/Central_Electricity_Authority_Measures_relating_to_Safety_and_Electric_Supply_Regulations_2023.pdf"),
          ("Chief Electrical Inspector, Maharashtra — online services", "https://www.ceimah.in/online-services"),
          ("Duties of the Electrical Inspector, CEI Maharashtra", "https://ceimah.in/uploads/cie/gallery/media/about%20us%20-%20DutiesofElectricalInspector-1.pdf"),
          ("MSEDCL Conditions of Supply", "https://www.mahadiscom.in/wp-content/uploads/2018/08/CoS_MSEDCL_2010.pdf"),
          ("Aaple Sarkar — Right to Service time limits", "https://aaplesarkar.mahaonline.gov.in/en/Login/Certificate_Documents?ServiceId=6081")]),

dict(slug="guide-truck-mounted-boom-lift-safety-uses",
 date="6 December 2026",
 title="Truck-Mounted Boom Lift: Uses, Cost & Safety vs Ladders/Scaffolds | Safeline Electricals",
 meta="When a 13 m truck-mounted boom lift is the right call, what it costs in Navi Mumbai, Thane and Raigad, when it is not the right tool, and the safety case over ladders and scaffolding.",
 h1="Truck-mounted boom lift: when it's the right call, and why it's safer than a ladder or scaffold",
 short="What our 13 m diesel boom lift is good for, when it isn't, and the safety case.",
 intro="Safeline Electricals runs a 13 m diesel truck-mounted boom lift across Navi Mumbai, Thane and Raigad, with our own operating crew, from Rs 10,000 per day for an 8-hour shift. This post covers what it's actually good for, what it isn't, and the safety case for using one.",
 minutes=5,
 sections=[
  ("What it gets used for", """<p>Most of our <a href="{u:truck-mounted-boom-lift-rental-service-for-industrial}">boom lift work</a> falls into a few buckets:</p>
<ul>
<li><b><a href="{u:street-light-pole-light-installation-navi-mumbai}">Street light</a> and <a href="{u:high-mast-lighting}">high mast lighting</a></b> — fixture replacement, lamp changes, alignment, wiring repairs</li>
<li><b><a href="{u:overhead-line-works}">Overhead line work</a></b> — stringing, repairs and maintenance on lines up to 33 kV</li>
<li><b>Factory and warehouse maintenance</b> — high bay lights, roof-level cable runs, duct and pipe work, exhaust fans, crane gantry access</li>
<li><b>Signage, cladding and facade work</b> on industrial buildings</li>
<li><b>Inspection</b> — anything where an engineer needs to physically reach and look at something at height</li></ul>
<p>The common thread is scattered work. If you have forty light fittings across a compound, scaffolding is the wrong tool. A boom lift drives to each one.</p>"""),
  ("Why it beats scaffolding and ladders", """<p><b>Setup time.</b> Scaffolding takes hours to erect and hours to dismantle, and that labour is on your bill before any actual work happens. A truck-mounted lift drives in, sets its outriggers and is working in minutes.</p>
<p><b>Repositioning.</b> Moving a scaffold means dismantling and rebuilding it. Moving a boom lift means driving ten metres. On a job spread across a compound, this is usually the whole difference in the quote.</p>
<p><b>Reach over obstacles.</b> A boom articulates. It gets over a machine, a parked vehicle, a drain or a planted area to a point a vertical scaffold simply cannot reach from the ground directly below.</p>
<p><b>No structure left standing overnight.</b> A scaffold stays on your site, in your way, and is a hazard and a liability until it comes down. The lift leaves with the truck.</p>"""),
  ("The safety case", """<p>This is the part worth taking seriously, because the numbers in India are not good. Construction is the second most hazardous sector in the country, averaging around 38 fatal accidents a day, and a 2019 IIT Delhi study found that falls, electrocutions and collapsing walls and scaffolding are the leading causes of work-related deaths in the sector. It is not only a construction problem either — the Karnataka Department of Factories, Boilers and Industrial Safety has reported that nearly 25 per cent of worker fatalities in manufacturing industries are linked to falls from height.</p>
<p>What a boom lift changes:</p>
<ul>
<li>The worker stands on a guarded platform with a railing, not on a rung. A ladder gives you nothing but balance.</li>
<li>There is a designed anchor point for a full-body harness inside the basket.</li>
<li>Fewer people are exposed. One or two people in the basket, instead of a crew erecting and dismantling a structure at height.</li>
<li>Erecting and dismantling scaffolding is itself one of the highest-risk tasks on any site. A boom lift removes that task entirely.</li>
<li>The base is stable and engineered — outriggers on a truck chassis, not a ladder footed on uneven ground by whoever was nearby.</li>
<li>The platform can be positioned exactly, so nobody is leaning or overreaching. Overreaching is how most basket incidents happen.</li></ul>
<p>For compliance, work at height is generally treated as anything above 1.8 m where a fall hazard exists, and standard practice across Indian sites includes a height work permit, a documented risk assessment, a trained worker under continuous supervision, medical fitness for the people going up, and a harness anchored properly. A boom lift with a trained operating crew makes all of that straightforward to satisfy and to document. Scaffolding and ladders make it harder.</p>
<p>One point specific to us: we are a licensed electrical contractor, not a general equipment hire firm. When the work is near live overhead lines, maintaining safe approach distance is the hazard that matters most, and our crew works around live electrical systems every day.</p>"""),
  ("When a boom lift is the wrong tool", """<p>Worth saying plainly, because hiring the wrong machine wastes a day:</p>
<ul>
<li><b>Above 13 m.</b> Ours reaches 13 m. Beyond that you need a different machine.</li>
<li><b>Soft, uneven or unconsolidated ground.</b> Outriggers need firm bearing. Fresh fill, soft soil or a weak slab is a problem.</li>
<li><b>Indoors and tight spaces.</b> A truck-mounted unit needs access and room to set up. A scissor lift or an indoor spider lift suits that better.</li>
<li><b>Heavy or bulky material handling.</b> The basket carries people and tools, not loads. That is a crane job.</li>
<li><b>Long static work in one spot.</b> If a team will be at a single location for weeks, scaffolding may genuinely be cheaper.</li></ul>
<p>If your job falls into one of these, we will tell you so rather than send the truck.</p>"""),
  ("What to tell us when you enquire", """<p>To quote accurately and turn up with the right setup, we need:</p>
<ul>
<li>Site location and access route for a truck</li>
<li>Working height required and what the work is</li>
<li>Ground condition at the setup points</li>
<li>Date and expected number of shifts</li>
<li>Whether there are live overhead lines or energised equipment nearby</li>
<li>Any site entry requirements — gate pass, safety induction, work permit</li></ul>
<p>Call or WhatsApp <a href="tel:+919372156520">+91 93721 56520</a> with those details and we will confirm availability and cost.</p>
<p>Rate starts at Rs 10,000 per day for an 8-hour shift, including the operating crew. We work across Taloja MIDC, Turbhe, Vashi, Kalamboli, Dronagiri, Thane district including Ambarnath, and Khopoli, Alibaug and surrounding Raigad industrial areas.</p>"""),
 ],
 sources=[("IIT Delhi study on fatal accidents in Indian construction (falls, electrocutions and collapsing scaffolding)", "https://mediaindia.eu/society/construction-workplace-safety/"),
          ("Karnataka Department of Factories, Boilers and Industrial Safety — 25% of industrial fatalities caused by falls from height", "https://timesofindia.indiatimes.com/city/bengaluru/25-of-industrial-fatalities-caused-by-falls-from-heights-in-karnataka-dept/articleshow/125772223.cms")]),

dict(slug="guide-taloja-ttc-midc-msedcl-power-connection-checklist",
 date="6 December 2026",
 title="Setting Up Power in Taloja or TTC MIDC, Navi Mumbai: MSEDCL & MIDC Checklist | Safeline Electricals",
 meta="Step-by-step power connection checklist for factories in Taloja MIDC and TTC MIDC (Turbhe, Mahape, Rabale, Pawne): MSEDCL Vashi & Panvel circles, MIDC documents, 22 kV supply and timelines.",
 h1="Setting up power for a factory in Taloja or TTC MIDC: MSEDCL and MIDC checklist",
 short="Local MSEDCL offices, MIDC documents, 22 kV norms and how to avoid charging delays.",
 intro="Getting an industrial power connection in Navi Mumbai's MIDC belts involves coordinating MIDC plot records, MSEDCL's local circle offices, and the Electrical Inspector. This checklist covers what factory owners in Taloja MIDC and TTC MIDC (Turbhe, Mahape, Rabale, Pawne) need ready before applying.",
 minutes=6,
 sections=[
  ("Know your local MSEDCL jurisdiction", """<p>Industrial areas in Navi Mumbai fall under MSEDCL's <b>Bhandup Urban Zone</b> and <b>Vashi Circle</b> (headquartered at Vidyut Building, Vashi). Taloja MIDC is handled through the <b>Panvel Urban Division / Taloja MIDC Sub-division</b>, while TTC MIDC units (Turbhe, Pawne, Mahape, Rabale) route through Vashi Circle divisions.</p>
<p>Confirming your exact sub-division and feeder early matters because technical feasibility depends on the nearest 22 kV or 11 kV switching station (such as Navade in Taloja) and available bay capacity.</p>"""),
  ("MIDC and statutory documents to keep ready", """<p>Before submitting the A-1 application on MSEDCL's Web Self Service (WSS) portal or through Maharashtra's <b>MAITRI / MIDC Single Window Clearance</b> system, keep these ready:</p>
<ul>
<li><b>MIDC occupancy proof</b> — Plot Allotment Letter, Possession Receipt, or registered MIDC Lease Agreement</li>
<li><b>Company KYC</b> — Company PAN, incorporation certificate / MoA &amp; AoA, and Board Resolution authorising the signatory</li>
<li><b>Statutory clearances</b> — DIC / Udyam registration or Factory Licence, and MPCB Consent to Establish (where applicable)</li>
<li><b>Load estimate &amp; SLD</b> — total connected load, proposed contract demand in kVA, and an <a href="{u:load-calculator}">initial transformer/load estimate</a></li></ul>"""),
  ("LT vs 22 kV HT in Taloja and TTC MIDC", """<p>Small sheds and workshops under the LT ceiling can take 415 V supply, while larger plants in Taloja and TTC MIDC typically take <b>22 kV High Tension (HT)</b> supply (see <a href="{u:guide-ht-vs-lt-connection}">HT or LT connection: which one does your plant need?</a>).</p>
<p>If your unit needs HT supply, plan your <a href="{u:electrical-substation-installation-navi-mumbai}">substation</a> yard, <a href="{u:kiosk}">HT metering kiosk</a>, and <a href="{u:transformer-installation-navi-mumbai}">transformer installation</a> early — MSEDCL releases the connection only after the Electrical Inspector grants charging permission.</p>"""),
  ("How to avoid weeks of delay", """<ul>
<li>Apply for Electrical Inspector <b>plan approval</b> before ordering the transformer or pouring the substation plinth (see <a href="{u:guide-electrical-inspector-approval-maharashtra}">Electrical Inspector approval in Maharashtra</a>).</li>
<li>Pay MSEDCL's online feasibility/quotation demand note promptly so line-extension or bay work is scheduled without losing queue priority.</li>
<li>Submit the licensed contractor's Test Report and APFC power-factor details together so meter installation is not held back for paperwork.</li></ul>
<p>Need help with <a href="{u:msedcl-load-sanction-navi-mumbai}">MSEDCL load sanction</a> or <a href="{u:liasoning-work-MSEDCL-PWD-navi-mumbai}">MSEDCL liaisoning in Navi Mumbai</a>? Share your MIDC plot number and estimated kVA load with our team.</p>"""),
 ],
 sources=[("MSEDCL Bhandup Urban Zone (Vashi Circle & Panvel Urban Division)", "https://www.mahadiscom.in/wp-content/uploads/2019/03/Bhandup_english.pdf"),
          ("MSEDCL Web Self Service (WSS) – New Connection Portal", "https://wss.mahadiscom.in/wss/wss?uiActionName=getNewConnectionRequest&Lang=English"),
          ("MIDC Single Window Clearance Services", "https://services.midcindia.org/services/"),
          ("MAITRI – Maharashtra Single Window Portal", "https://maitri.maharashtra.gov.in")]),

dict(slug="guide-22kv-supply-navi-mumbai-thane-substation",
 date="6 December 2026",
 title="Why Navi Mumbai & Thane Industries Get 22 kV Supply (And What Changes) | Safeline Electricals",
 meta="Why MSEDCL supplies most industrial units in Navi Mumbai, Taloja, TTC and Thane at 22 kV instead of 11 kV, and what changes for your RMU, transformer, kiosk and Electrical Inspector approval.",
 h1="Why most Navi Mumbai and Thane industries get 22 kV supply (and what it means for your substation)",
 short="How 22 kV distribution in Vashi, Taloja, Thane and Raigad affects your RMU, transformer and clearances.",
 intro="If you are moving or expanding a factory from Mumbai or another state into Navi Mumbai, Taloja MIDC, or Thane, one surprise is common: your HT supply is 22 kV, not 11 kV. Here is why MSEDCL uses 22 kV across this belt and what changes in your substation.",
 minutes=5,
 sections=[
  ("Where MSEDCL runs 22 kV networks", """<p>Under MSEDCL's Commercial Circular 311 and network planning, several high-density industrial circles around Mumbai — including <b>Vashi, Thane, Kalyan, Vasai and Pen (Raigad)</b> — operate primarily on a <b>22 kV HT distribution network</b> rather than 11 kV.</p>
<p>In practical terms, whether your plant is in TTC MIDC (Turbhe, Mahape, Rabale), Taloja MIDC, Ambernath, or Khopoli, an HT connection will almost always be sanctioned at 22 kV (or 33 kV for very large loads).</p>"""),
  ("What changes in your substation equipment", """<p>Specifying 11 kV equipment for a 22 kV feeder is an expensive mistake. Everything on the primary side must be rated for 22 kV (24 kV equipment class):</p>
<ul>
<li><b><a href="{u:22-11-kv-rmu}">22 kV RMU (Ring Main Unit)</a> or VCB</b> — switchgear, SF6/vacuum breakers, and busbars must carry 24 kV insulation class and matching fault-level ratings.</li>
<li><b><a href="{u:kiosk}">HT Metering Kiosk</a></b> — CTs and PTs inside the metering cubicle must match 22 kV ratio and MSEDCL accuracy specifications.</li>
<li><b><a href="{u:transformer-installation-navi-mumbai}">Step-down Transformer</a></b> — primary winding rated 22 kV / 433 V (unless you specify a dual-ratio 22/11 kV transformer for future relocation).</li>
<li><b><a href="{u:ht-lt-cable-upto-33kv}">HT Cables</a> &amp; <a href="{u:ht-joint-kit}">Joint Kits</a></b> — 22 kV (E) grade XLPE armoured cable and 24 kV heat-shrink / cold-shrink termination kits.</li></ul>"""),
  ("Clearances, earthing and Electrical Inspector checks", """<p>Higher voltage requires larger physical clearances inside the substation room or outdoor yard, proper fencing/interlocking under Chapter VI of the CEA Safety Regulations 2023, and separate neutral and body <a href="{u:earthing-system-installation-navi-mumbai}">earthing pits</a>.</p>
<p>Your Electrical Inspector <b>plan approval</b> drawing must explicitly show 22 kV clearances and protection settings before you procure equipment (see <a href="{u:guide-electrical-inspector-approval-maharashtra}">plan approval and charging permission</a>).</p>"""),
  ("Why 22 kV helps your plant long-term", """<p>Compared to 11 kV, a 22 kV feeder carries twice the power for the same current, which means lower line losses, better voltage regulation during peak industrial shifts, and cleaner headroom if you later apply for a load enhancement.</p>"""),
 ],
 sources=[("MSEDCL Commercial Circular 311 – 22 kV network circles and wheeling losses", "https://www.mahadiscom.in/consumer/wp-content/uploads/2018/10/Comm_Cir_311.pdf"),
          ("MSEDCL Guidelines – contract demand limits by voltage (MERC SoP Regulations)", "https://www.mahadiscom.in/consumer/wp-content/uploads/2019/09/Guidelines-Non-SoP.pdf"),
          ("CEA (Measures relating to Safety and Electric Supply) Regulations, 2023", "https://cea.nic.in/wp-content/uploads/page/2025/09/Central_Electricity_Authority_Measures_relating_to_Safety_and_Electric_Supply_Regulations_2023.pdf")]),

dict(slug="guide-monsoon-coastal-corrosion-electrical-checklist-navi-mumbai",
 date="6 December 2026",
 title="Monsoon & Coastal Corrosion Electrical Checklist for Navi Mumbai Factories | Safeline Electricals",
 meta="Pre-monsoon and coastal humidity electrical maintenance checklist for factories in Navi Mumbai, Taloja MIDC, Pawne and TTC: earthing pits, IR testing, LT panels, HT terminations and AMC.",
 h1="Monsoon and coastal corrosion checklist for factory electrical systems in Navi Mumbai",
 short="Preventing moisture tracking, corroded earth pits and monsoon breakdowns in Taloja and TTC.",
 intro="Navi Mumbai's coastal humidity, heavy June–September monsoon, and chemical-belt air in Taloja, Pawne, and TTC MIDC punish electrical equipment. Most monsoon shutdowns are preventable if panels, terminations, and earthing are checked before the rains arrive.",
 minutes=5,
 sections=[
  ("Why Navi Mumbai plants see more electrical faults in monsoon", """<p>High relative humidity combined with industrial dust and salt-laden air creates conductive films across insulators, busbars, and cable terminations. Under Regulation 43 and Chapter IV of the CEA Safety Regulations 2023, installations must be kept free from unsafe leakage currents and maintained with verifiable insulation and earthing values.</p>"""),
  ("Pre-monsoon &amp; coastal inspection checklist", """<ul>
<li><b><a href="{u:lt-panels-supplying-navi-mumbai}">LT panels &amp; switchgear</a></b> — check door gaskets, clean dust/salt deposits, verify space heaters and thermostats inside outdoor/semi-outdoor panels, and tighten busbar/lug terminations.</li>
<li><b>Insulation Resistance (IR) &amp; <a href="{u:ht-joint-kit}">HT terminations</a></b> — megger-test HT/LT feeders and inspect outdoor 22 kV terminations, lightning arresters, and cable glands for moisture ingress or tracking marks.</li>
<li><b><a href="{u:transformer-installation-navi-mumbai}">Transformers</a></b> — check silica gel breather colour (replace if pink), inspect oil level and gaskets, and test transformer oil BDV (breakdown voltage) before peak humidity.</li>
<li><b><a href="{u:earthing-system-installation-navi-mumbai}">Earthing pits &amp; bonding</a></b> — inspect GI/copper strips for corrosion at bolted joints, clean chamber covers, and record dry-season vs wet-season values (see <a href="{u:guide-earthing-testing}">earthing testing for factories</a>).</li>
<li><b><a href="{u:cable-tray-laying-installation-in-navi-mumbai}">Cable trays</a> &amp; trenches</b> — clear blocked drainage in outdoor cable trenches so underground cables do not sit submerged for months.</li></ul>"""),
  ("Keep a dated maintenance log", """<p>Under Regulation 32 of the CEA Safety Regulations 2023, periodic testing and inspection records are part of statutory compliance for both LV and HV installations. Logging IR values, earth resistance, and thermal/torque checks during a planned shutdown avoids emergency breakdowns during heavy rain.</p>
<p>Our <a href="{u:amc-electrical-contractors-navi-mumbai}">electrical AMC service in Navi Mumbai</a> includes scheduled pre-monsoon preventive maintenance and 24x7 breakdown support across Taloja, TTC, and Thane.</p>"""),
 ],
 sources=[("CEA (Measures relating to Safety and Electric Supply) Regulations, 2023 – Regulations 32, 43 & Chapter IV", "https://cea.nic.in/wp-content/uploads/page/2025/09/Central_Electricity_Authority_Measures_relating_to_Safety_and_Electric_Supply_Regulations_2023.pdf"),
          ("BIS draft revision of IS 3043 (Code of practice for earthing)", "https://services.bis.gov.in/tmp/PETD25426877_02112024_1.pdf")]),

dict(slug="guide-warehouse-cold-storage-electrical-safety-navi-mumbai",
 date="6 December 2026",
 title="Electrical & Safety Compliance for Warehouses in Kalamboli, Panvel & Dronagiri | Safeline Electricals",
 meta="Electrical safety, Fire NOC, Form B, RCCB/ELCB protection, DG backup and lighting compliance for warehouses and cold storages in Kalamboli, Panvel, Taloja and Dronagiri (JNPT).",
 h1="Electrical and safety compliance for warehouses and cold storages in Kalamboli, Panvel and Dronagiri",
 short="Fire NOC, Electrical Inspector rules, RCCB protection and DG/lighting checks for logistics hubs.",
 intro="Warehouses and cold storages around Kalamboli, Panvel, Taloja, and the Dronagiri–JNPT corridor combine high fire-load packaging with continuous refrigeration, MHE battery charging, and high-bay lighting. Here is what statutory inspectors and insurers check.",
 minutes=6,
 sections=[
  ("1. Maharashtra Fire Act &amp; Fire NOC requirements", """<p>Under the <b>Maharashtra Fire Prevention and Life Safety Measures Act, 2006</b>, warehouses (Group H storage occupancy under NBC) require a <b>Provisional Fire NOC</b> at planning and a <b>Final Fire NOC</b> before occupancy. Once operational, owners must also submit bi-annual <b>Form B</b> compliance certificates (January and July) through a licensed agency.</p>
<p>Because electrical short circuits and overloaded panels are leading ignition risks in storage facilities, fire authorities and property insurers routinely ask for an <b>Electrical Safety Audit</b> and thermal scanning report alongside Fire NOC renewals.</p>"""),
  ("2. Electrical Inspector &amp; CEA 2023 safety rules", """<ul>
<li><b>Buildings taller than 15 m or HT loads</b> — require <a href="{u:guide-electrical-inspector-approval-maharashtra}">Electrical Inspector plan approval and charging permission</a> before supply is released.</li>
<li><b>Residual current protection (Regulation 44)</b> — CEA Safety Regulations 2023 mandate RCD/RCCB/ELCB protection (30 mA sensitivity on final/socket circuits, and graded earth-leakage protection on distribution boards) to prevent shock and electrical fires.</li>
<li><b>Earthing &amp; loop impedance (Regulation 43)</b> — dedicated <a href="{u:earthing-system-installation-navi-mumbai}">earthing pits</a> for main LT panels, dock levellers, racking structures, and forklift charging bays so protective devices trip immediately on fault.</li></ul>"""),
  ("3. Cold storage DG backup, panels and high-bay lighting", """<ul>
<li><b><a href="{u:dg-set}">DG sets</a> &amp; changeover</b> — cold storages cannot afford compressor downtime; DG sets have their own CEI plan approval and energisation filing, plus interlocking on AMF/synchronising panels.</li>
<li><b><a href="{u:lt-panels-supplying-navi-mumbai}">LT &amp; APFC panels</a></b> — size main breakers and <a href="{u:power-factor-calculator}">APFC capacitor banks</a> for compressor starting currents and harmonic loads from VFD drives.</li>
<li><b>High-bay &amp; yard lighting</b> — schedule <a href="{u:truck-mounted-boom-lift-rental-service-for-industrial}">boom lift</a> or scissor-lift maintenance for external <a href="{u:high-mast-lighting}">high mast</a> and loading-bay fixtures instead of unsafe makeshift ladders.</li></ul>
<p>Setting up or auditing a warehouse in Kalamboli, Panvel, or Dronagiri? <a href="{u:contact}">Talk to our engineers</a> for turnkey LT/HT execution, Electrical Inspector clearance, and preventive AMC.</p>"""),
 ],
 sources=[("CEA (Measures relating to Safety and Electric Supply) Regulations, 2023 – Regulations 43, 44 & 45", "https://cea.nic.in/wp-content/uploads/page/2025/09/Central_Electricity_Authority_Measures_relating_to_Safety_and_Electric_Supply_Regulations_2023.pdf"),
          ("Chief Electrical Inspector, Maharashtra – online services & approvals", "https://www.ceimah.in/online-services"),
          ("Maharashtra Fire Prevention and Life Safety Measures Act, 2006 – Form B & Fire NOC compliance", "https://mahafireservice.gov.in")]),
]

# ---------------------------------------------------------------- old URLs -> new pages (301)
OLD_REDIRECTS = {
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
           ("transformer-substation-building.jpg","Transformer substation building"),("hv-switchgear-yard.jpg","High-voltage switchgear yard"),
           ("outdoor-transformer-unit.jpg","Outdoor substation transformer"),("electrical-switchgear-bay.jpg","Electrical switchgear bay"),
           ("electrical-panel.jpg","Industrial electrical panel"),("overhead-line-worker.jpg","Overhead line works"),
           ("boom-lift-lighting-service.jpg","Boom lift lighting maintenance"),("high-mast-lamp.jpg","High mast lighting"),
           ("solar-plant","Solar plant"),("engineers-drawings","Engineers reviewing drawings"),("site-survey","Site survey"),
           ("engineering-team","Engineering team"),("site-team","Site team at work"),("concrete-work","Concrete work"),
           ("pipeline-welding","Pipeline welding"),("pipeline-welding-2","Welding on site"),("pipeline-laying","Pipeline laying"),
           ("road-survey","Survey on road works"),("road-works","Road works"),("road-works-2","Road construction"),
           ("road-works-3","Road surfacing"),("road-works-4","Highway works")]
