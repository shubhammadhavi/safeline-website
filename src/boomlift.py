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
import os, json, html, shutil

esc = html.escape
SITE = "https://safelineelectricals.com/"
PHONE = "+919372156520"
PHONE_TXT = "+91 93721 56520"
WA = "919372156520"

# ---- Settings -------------------------------------------------------------
RATE = 10000            # ₹ per day (8-hour shift, operator included) inside the Navi Mumbai zone
MAX_H = 13              # working height of the machine we have today, metres
# Google Ads conversion fired on a lead (form sent, call click, WhatsApp click) on these pages only.
# Leave "" to use the site's ADS_CONVERSION from pages.py. Best: create a separate
# "Boom lift lead" conversion action in Google Ads and paste its send_to value here.
LIFT_ADS_CONVERSION = ""

# Area options in the quote form: (group, [(label, zone)]). Zone "nm" = flat ₹10,000/day;
# "far" = ₹10,000/day plus transport quoted by distance; "out" = outside the usual area.
AREAS = [
 ("Navi Mumbai", [("Taloja / Kharghar / Kalamboli", "nm"), ("Panvel / New Panvel", "nm"), ("Belapur / Nerul / Seawoods", "nm"),
                  ("Vashi / Sanpada / Turbhe", "nm"), ("Airoli / Ghansoli / Rabale / Mahape", "nm"), ("Ulwe / Dronagiri", "nm")]),
 ("Thane district", [("Thane city / Wagle Estate", "far"), ("Kalyan / Dombivli", "far"), ("Bhiwandi", "far"),
                     ("Ulhasnagar / Ambernath", "far"), ("Badlapur", "far")]),
 ("Mumbai", [("Eastern suburbs (Chembur / Ghatkopar / Mulund)", "far"), ("Western suburbs (Andheri / Goregaon / Borivali)", "far"),
             ("Central / South Mumbai", "far")]),
 ("Raigad", [("Uran / JNPT", "far"), ("Rasayani / Patalganga", "far"), ("Pen", "far"), ("Khopoli / Khalapur", "far"), ("Alibag", "far")]),
 ("Other", [("Somewhere else", "out")]),
]

# Words people type into Google, mapped to the phrase shown in the main page's headline.
# Only these fixed phrases are ever shown; the visitor's own text is never put on the page.
KW_MAP = [("hydraulic ladder", "Hydraulic Ladder"), ("ladder", "Hydraulic Ladder"), ("sky lift", "Sky Lift"), ("skylift", "Sky Lift"),
          ("cherry", "Cherry Picker"), ("man lift", "Man Lift"), ("manlift", "Man Lift"), ("aerial", "Aerial Work Platform"),
          ("bucket", "Bucket Truck"), ("platform", "Aerial Work Platform"), ("boom", "Boom Lift")]

JOBS = ["Street light / pole light", "Hoarding / signboard", "Painting / facade / glass cleaning", "CCTV / cabling / wiring",
        "Factory or warehouse (high bay, roof, pipes)", "Tree trimming", "Event / pandal lighting", "Something else"]

NAMES = [("Boom lift", "the standard trade name"), ("Hydraulic ladder", "what most site supervisors call it"),
         ("Sky lift", "common with hoarding and signage crews"), ("Cherry picker", "the British name, used by many companies"),
         ("Man lift", "used in factories and plants"), ("Aerial work platform (AWP)", "the safety-standard term"),
         ("Bucket truck", "a truck with a basket on a boom"), ("Seedhi wali gaadi / ladder gaadi", "what many people ask for on the phone")]

USES = [("Street and pole lights", "Fixture and lamp changes, wiring repairs and alignment on poles up to 13 m."),
        ("Hoardings and signboards", "Flex changes, lighting and repairs on hoardings, shop and building signs."),
        ("Painting, facades and glass", "Touch-up painting, facade repairs, glass and ACP cleaning on low-rise buildings."),
        ("CCTV, cabling and wiring", "Cameras, cable runs and junction boxes on poles, walls and building fronts."),
        ("Factories and warehouses", "High bay lights, roof-level cable trays, pipes, ducts and exhaust fans."),
        ("Trees", "Trimming branches near buildings, roads and power lines."),
        ("Events and pandals", "Lighting rigs, decoration and banners for events and festivals."),
        ("Overhead power lines", "Line and pole work, run by our own licensed electrical crew.")]

# ---- Pages ----------------------------------------------------------------
LOC = "Navi Mumbai, Thane, Mumbai & Raigad"
PAGES = [
 dict(slug="rent-boom-lift", kw="Boom Lift", main=True,
  title=f"Rent a Boom Lift in {LOC} | From ₹10,000/day",
  meta=f"Boom lift on rent with operator in {LOC}. 13 m truck-mounted lift for street lights, hoardings, painting, CCTV and factory work. ₹10,000 per day in Navi Mumbai. Instant quote.",
  kicker="Boom lift on rent with operator",
  intro="Need to work at height for a day or a week? Our 13 m truck-mounted boom lift comes to your site with a trained operator. Get a price in under a minute, then confirm on a call or WhatsApp.",
  alias="Whatever you call it – boom lift, hydraulic ladder, sky lift, cherry picker or man lift – it is the same machine: a truck with a basket on a boom that lifts one or two people and their tools safely to the work.",
  faq=[]),
 dict(slug="hydraulic-ladder-on-rent", kw="Hydraulic Ladder",
  title=f"Hydraulic Ladder on Rent in {LOC} | ₹10,000/day",
  meta=f"Hydraulic ladder (boom lift) on rent with operator in {LOC}. 13 m truck-mounted, for street lights, hoardings and building work. ₹10,000 per day in Navi Mumbai.",
  kicker="Hydraulic ladder on rent",
  intro="Looking for a hydraulic ladder on hire? What most people call a hydraulic ladder is a truck-mounted boom lift – a basket on a hydraulic arm that takes your worker up to 13 m with a proper railing and harness point, instead of a ladder.",
  alias="A hydraulic ladder, a ladder truck and a boom lift are the same thing for most jobs. Ours is a 13 m truck-mounted unit with a basket, so your worker stands in a guarded platform instead of on a rung.",
  faq=[("Is a hydraulic ladder the same as a boom lift?", "For most jobs, yes. People say hydraulic ladder for a truck with a hydraulic arm that lifts a worker. Ours is a boom lift with a basket, which is safer than a ladder because the worker stands inside a railing with a harness point."),
       ("How high does your hydraulic ladder go?", "Our unit has a 13 m working height, about a 4-storey building or a tall street light pole. If you need more, tell us in the quote form and we will arrange a suitable machine.")]),
 dict(slug="sky-lift-on-rent", kw="Sky Lift",
  title=f"Sky Lift on Rent in {LOC} | ₹10,000/day with Operator",
  meta=f"Sky lift on hire in {LOC} for hoardings, signboards, street lights and facades. 13 m truck-mounted boom lift with operator, ₹10,000 per day in Navi Mumbai.",
  kicker="Sky lift on rent",
  intro="Sky lift is what many hoarding, signage and lighting crews call a boom lift. Ours is a 13 m truck-mounted sky lift that comes with an operator, sets up in minutes and moves from one spot to the next on its own wheels.",
  alias="Sky lift, boom lift and cherry picker all mean a basket on a boom. Ours is truck-mounted, so it drives along a road of hoardings or a row of poles without being dismantled.",
  faq=[("What is a sky lift?", "A sky lift is a boom lift: a basket on a hydraulic arm, usually mounted on a truck, that lifts workers to height. Ours reaches 13 m working height."),
       ("Can the sky lift work on a road?", "Yes, it is truck-mounted and sets up on its outriggers at the roadside. For work on public roads you may need permission from the local authority or traffic police; tell us and we will plan for it.")]),
 dict(slug="cherry-picker-on-rent", kw="Cherry Picker",
  title=f"Cherry Picker Hire in {LOC} | Truck Mounted, 13 m",
  meta=f"Cherry picker hire in {LOC}. 13 m truck-mounted cherry picker with operator for maintenance, lighting, signage and facade work. ₹10,000 per day in Navi Mumbai.",
  kicker="Cherry picker hire",
  intro="Cherry picker hire for maintenance teams, facility managers and contractors. Our truck-mounted cherry picker reaches 13 m, arrives with its own operator and is ready to work within minutes of reaching your site.",
  alias="Cherry picker is the British name for a boom lift with a basket. Many multinational companies and facility teams use it, while site crews say hydraulic ladder or sky lift. It is the same machine.",
  faq=[("Is a cherry picker the same as a boom lift?", "Yes. Cherry picker is another name for a boom lift with a personnel basket. Ours is truck-mounted with 13 m working height."),
       ("Do you supply an operator with the cherry picker?", "Yes. The lift always comes with our trained operator. Your team works from the basket; the operator handles the machine.")]),
 dict(slug="man-lift-on-rent", kw="Man Lift",
  title=f"Man Lift on Rent in {LOC} | Boom Lift with Operator",
  meta=f"Man lift on rent in {LOC} for factory, warehouse and plant maintenance. 13 m truck-mounted boom lift with operator, ₹10,000 per day in Navi Mumbai.",
  kicker="Man lift on rent",
  intro="Man lift on rent for plants, factories and warehouses across Taloja, Turbhe, Thane, Bhiwandi and Raigad. A 13 m truck-mounted boom lift with operator for high bay lights, roof-level cable trays, pipe racks and building maintenance.",
  alias="In plants a man lift means any machine that lifts a person to a work point. Ours is a truck-mounted boom lift with a basket. It suits outdoor and yard work best; for work deep inside a building, a scissor or spider lift may suit better.",
  faq=[("Can the man lift work inside a factory?", "It works anywhere a truck can drive in and set up on firm ground with enough headroom, such as large sheds, yards and open bays. For tight indoor spaces a scissor or spider lift is better; tell us the job and we will advise."),
       ("Can you work with our plant's permit system?", "Yes. Our crew works on industrial sites every day and will follow your gate pass, safety induction and work-at-height permit process.")]),
]

COMMON_FAQ = [
 ("How much does it cost to rent a boom lift?", f"₹{RATE:,} per day for an 8-hour shift inside Navi Mumbai, with operator. For Thane, Mumbai, Kalyan, Ambernath, Badlapur and Raigad we add a transport charge based on distance from Taloja. Use the quote form for an estimate."),
 ("How high can it reach?", f"{MAX_H} m working height, about a 4-storey building or a tall street light pole. Need more height? Tell us in the form and we will arrange a suitable lift."),
 ("Does an operator come with it?", "Yes, every booking includes our trained operator. You cannot hire the machine without the operator."),
 ("How many people can go up in the basket?", "One or two people with their hand tools. The basket is for people and tools, not for lifting heavy material – that is a crane job."),
 ("What do you need at the site?", "Truck access to the work point, firm ground for the outriggers, and enough space to set up. Tell us about overhead power lines, gate passes or permits in advance."),
 ("How soon can I book?", "Call or WhatsApp with your date. Availability depends on bookings that day; we confirm on the call."),
 ("Which areas do you cover?", "Navi Mumbai, Panvel, Taloja, Thane, Kalyan, Dombivli, Bhiwandi, Ambernath, Badlapur, Mumbai and Raigad (Uran, Pen, Rasayani, Khopoli, Alibag) – roughly 55 km around our Taloja base."),
]

# ---- Styles ---------------------------------------------------------------
CSS = """
:root{--ink:#14171a;--ink2:#2a2f35;--mute:#5a6169;--line:#e3ded3;--paper:#f7f5f0;--card:#fff;--hv:#ffb800;--hv2:#e6a400;--hvl:#fff4d6;--ok:#1d7a3a;--okl:#e5f3e8;--warn:#9a5b00;--sg:#173d1e}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font:400 16px/1.6 Inter,system-ui,sans-serif;color:var(--ink);background:var(--paper);overflow-wrap:break-word}
h1,h2,h3{font-family:Archivo,Inter,sans-serif;font-stretch:80%;font-weight:800;line-height:1.08;margin:0 0 .4em;letter-spacing:-.01em}
h2{font-size:clamp(28px,3.6vw,44px)}h3{font-size:20px;font-stretch:90%;font-weight:700}
a{color:inherit}img{max-width:100%;display:block}
.w{max-width:1180px;margin:0 auto;padding:0 max(4vw,16px)}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;z-index:99;background:#fff;padding:8px 12px}
:focus-visible{outline:3px solid var(--hv);outline-offset:2px}
.top{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:30}
header.site{position:sticky;top:0;z-index:30;background:#fff;color:#18201a;border-bottom:1px solid #e3e8e3;padding:0 max(5vw,16px);font-family:Inter,sans-serif}
header.site .wrap{max-width:1200px;margin:0 auto;display:flex;align-items:center;gap:20px;min-height:76px;position:relative}
header.site .logo img{height:54px;width:auto;display:block}
header.site nav{margin-left:auto;display:flex;gap:4px}
header.site nav>a{text-decoration:none;font-weight:500;white-space:nowrap;padding:10px 12px;border-radius:6px;color:#18201a;transition:background-color .2s,color .2s}
header.site nav>a:hover{background:#eef3ee;color:#173d1e}
header.site .menu{display:none;margin-left:auto;background:none;border:1px solid #cfd8cf;border-radius:6px;min-height:44px;padding:0 14px;font:600 15px Inter,sans-serif;color:#18201a;cursor:pointer}
header.site .hq{display:inline-flex;border:2px solid transparent;align-items:center;min-height:48px;padding:0 22px;border-radius:6px;font:600 16px Inter,sans-serif;text-decoration:none;white-space:nowrap;background:#d93a2b;color:#fff;transition:background-color .2s}
header.site .hq:hover{background:#b92e21}
.dd{position:relative}
.ddb{display:inline-flex;align-items:center;gap:4px;background:none;border:0;font:500 16px Inter,sans-serif;color:inherit;padding:10px 12px;border-radius:6px;cursor:pointer;min-height:44px;transition:background-color .2s,color .2s}
.ddb:hover,.ddb[aria-expanded=true]{background:#eef3ee;color:#173d1e}.chev{transition:transform .2s}.ddb[aria-expanded=true] .chev{transform:rotate(180deg)}
.ddp{position:absolute;top:calc(100% + 8px);left:-120px;width:min(920px,92vw);background:#fff;color:#18201a;border:1px solid #dfe5df;border-radius:10px;box-shadow:0 12px 32px #0000001f;padding:22px 24px;z-index:40}
.ddp[hidden]{display:none}.ddg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.ddh{font:700 13px Inter,sans-serif;color:#4b5650;margin:0 0 8px}
.ddp ul{list-style:none;margin:0;padding:0}.ddp li a{display:block;padding:6px 0;font-size:15px;font-weight:400;line-height:1.35;white-space:normal;text-decoration:none;color:#18201a;border-radius:4px}
.ddp li a:hover{color:#173d1e;text-decoration:underline}
.ddall{display:inline-block;margin-top:16px;padding-top:14px;border-top:1px solid #dfe5df;width:100%;font-weight:600;color:#173d1e;text-decoration:none}
@media(max-width:1100px){header.site nav{display:none;position:absolute;left:calc(-1 * max(5vw,16px));right:calc(-1 * max(5vw,16px));top:100%;background:#fff;flex-direction:column;padding:8px max(5vw,16px) 16px;border-bottom:1px solid #e3e8e3;max-height:calc(100dvh - 136px);overflow-y:auto;box-shadow:0 12px 24px #0000001a}
 header.site nav.open{display:flex}header.site .menu{display:block}header.site .hq{display:none}
 .dd{width:100%}.ddb{width:100%;justify-content:space-between;padding:10px 12px}
 .ddp{position:static;transform:none;width:auto;box-shadow:none;border:0;border-left:2px solid #dfe5df;border-radius:0;padding:4px 0 8px 14px;margin:0 0 6px 12px}
 .ddg{grid-template-columns:minmax(0,1fr);gap:10px}}
.top .w{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:68px}
.brand{display:flex;align-items:center;gap:12px}.brand a{text-decoration:none;color:inherit}.brand img{height:42px;width:auto}
.brand span{font:800 15px Archivo,sans-serif;font-stretch:85%;text-transform:uppercase;letter-spacing:.04em;border-left:2px solid var(--hv);padding-left:12px;line-height:1.15}
.brand small{display:block;font:500 12px Inter,sans-serif;letter-spacing:0;text-transform:none;color:var(--mute)}
.tact{display:flex;gap:10px;align-items:center}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:0 20px;border-radius:6px;border:2px solid var(--ink);background:var(--ink);color:#fff;font:700 16px Inter,sans-serif;text-decoration:none;cursor:pointer;transition:background-color .15s,color .15s,border-color .15s}
.btn:hover{background:var(--ink2)}.btn.hv{background:var(--hv);border-color:var(--hv);color:var(--ink)}.btn.hv:hover{background:var(--hv2);border-color:var(--hv2)}
.btn.ln{background:transparent;color:var(--ink)}.btn.ln:hover{background:var(--ink);color:#fff}.btn.wa{background:#1b8a4c;border-color:#1b8a4c}.btn.wa:hover{background:#146b3a}
.btn svg{width:20px;height:20px;flex:none}
.stripe{height:8px;background:repeating-linear-gradient(-45deg,var(--hv) 0 14px,var(--ink) 14px 28px)}
.hero{background:var(--ink);color:#fff;padding:clamp(32px,5vw,64px) 0 clamp(40px,5vw,72px)}
.hero .w{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start}
.kick{display:inline-block;background:var(--hv);color:var(--ink);font:800 13px Archivo,sans-serif;text-transform:uppercase;letter-spacing:.08em;padding:5px 10px;border-radius:3px;margin-bottom:16px}
.hero h1{font-size:clamp(36px,5.4vw,68px);color:#fff}.hero h1 em{font-style:normal;color:var(--hv)}
.hero p.lead{font-size:18px;color:#d4d8dc;max-width:56ch;margin:0 0 22px}
.facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:#3a4047;border:1px solid #3a4047;border-radius:8px;overflow:hidden;margin:0 0 22px}
.facts div{background:var(--ink);padding:14px 16px}.facts b{display:block;font:800 30px Archivo,sans-serif;font-stretch:80%;color:var(--hv);line-height:1}.facts span{font-size:13.5px;color:#c3c8cd}
.hero .cta{display:flex;flex-wrap:wrap;gap:12px}.hero .btn.ln{color:#fff;border-color:#fff}.hero .btn.ln:hover{background:#fff;color:var(--ink)}
.hero .q .btn.ln{color:var(--ink);border-color:var(--ink)}.hero .q .btn.ln:hover{background:var(--ink);color:#fff}
.hero figure{margin:26px 0 0;display:grid;grid-template-columns:120px minmax(0,1fr);gap:16px;align-items:center}
.hero figure img{border-radius:6px;aspect-ratio:3/4;object-fit:cover;width:120px}.hero figcaption{font-size:14px;color:#aeb4ba}
.hero figcaption b{color:#fff;display:block;font-size:15px;margin-bottom:2px}
.q{background:var(--card);color:var(--ink);border-radius:10px;box-shadow:0 18px 40px #0006;overflow:hidden;scroll-margin-top:84px}
.qh{display:flex;justify-content:space-between;align-items:center;padding:16px 20px;border-bottom:1px solid var(--line)}
.qh h2{font-size:24px;margin:0}.qh span{font-size:13px;color:var(--mute)}
.prog{display:grid;grid-template-columns:repeat(4,1fr);gap:4px;padding:0 20px;margin-top:14px}.prog i{height:5px;border-radius:3px;background:var(--line)}.prog i.on{background:var(--hv)}
.qb{padding:16px 20px 20px}
.step{border:0;margin:0;padding:0;min-width:0}.step[hidden]{display:none}
.step legend{font:700 17px Inter,sans-serif;padding:0;margin-bottom:12px}
.chips{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.chips label{position:relative;display:flex;align-items:center;min-height:48px;padding:8px 12px;border:1.5px solid var(--line);border-radius:6px;font-size:14.5px;line-height:1.3;cursor:pointer;transition:border-color .15s,background-color .15s}
.chips input{position:absolute;opacity:0;pointer-events:none}
.chips label:hover{border-color:#bfb7a6}.chips label:has(input:checked){border-color:var(--ink);background:var(--hvl);font-weight:600}
.chips label:has(input:focus-visible){outline:3px solid var(--hv);outline-offset:2px}
.hgt{display:grid;grid-template-columns:170px minmax(0,1fr);gap:16px;align-items:center}
.hgt svg{width:100%;height:auto;background:#eef3f7;border-radius:6px}
.fl{font-size:14px;color:var(--mute);display:block;margin:4px 0}
input[type=range]{width:100%;accent-color:var(--ink);min-height:32px}
.big{font:800 34px Archivo,sans-serif;font-stretch:80%;line-height:1}.big small{font:500 15px Inter,sans-serif;color:var(--mute)}
.fit{margin-top:10px;font-size:14px;padding:8px 10px;border-radius:6px;background:var(--okl);color:var(--ok)}.fit.no{background:var(--hvl);color:var(--warn)}
label.f{display:block;font-size:14px;font-weight:600;margin:0 0 12px}
label.f input,label.f select,label.f textarea{display:block;width:100%;margin-top:5px;min-height:46px;padding:10px 12px;border:1.5px solid #cfc8b9;border-radius:6px;font:400 16px Inter,sans-serif;color:var(--ink);background:#fff}
label.f textarea{min-height:76px;resize:vertical}label.f input:focus,label.f select:focus,label.f textarea:focus{border-color:var(--ink);outline:none;box-shadow:0 0 0 3px #ffb80066}
label.f .opt{font-weight:400;color:var(--mute)}
.r2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}
.days{display:flex;align-items:center;border:1.5px solid #cfc8b9;border-radius:6px;margin-top:5px;overflow:hidden;background:#fff}
.days button{width:46px;min-height:46px;border:0;background:var(--paper);font:700 20px Inter,sans-serif;cursor:pointer}.days button:hover{background:var(--line)}
.days output{flex:1;text-align:center;font-weight:600}
.err{display:block;color:#b3261e;font-size:13.5px;font-weight:500;margin-top:6px}
[aria-invalid=true]{border-color:#b3261e!important}
.est{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;margin-top:16px;padding:14px 16px;background:var(--paper);border-radius:8px;border-left:4px solid var(--hv)}
.est small{display:block;font-size:13px;color:var(--mute)}.est b{display:block;font:800 30px Archivo,sans-serif;font-stretch:80%;line-height:1.1}
.est p{margin:4px 0 0;font-size:13px;color:var(--mute);max-width:36ch}
.nav{display:flex;gap:10px;margin-top:14px}.nav .btn{flex:1}.nav .btn.ln[hidden]{display:none}
.hp{position:absolute;left:-9999px}
.done{padding:4px 0}.done h3{font-size:24px}.done[hidden]{display:none}
.done ul{list-style:none;padding:0;margin:12px 0;font-size:14.5px;border-top:1px solid var(--line)}.done li{display:flex;justify-content:space-between;gap:12px;padding:7px 0;border-bottom:1px solid var(--line)}.done li span{color:var(--mute)}
.done .btn{width:100%;margin-top:8px}.fine{font-size:12.5px;color:var(--mute);margin:12px 0 0}
section.b{padding:clamp(48px,6vw,88px) 0}section.alt{background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.sh{max-width:720px;margin-bottom:28px}.sh p{color:var(--mute);font-size:17px;margin:0}
.lab{font:800 13px Archivo,sans-serif;text-transform:uppercase;letter-spacing:.1em;color:var(--warn);margin:0 0 10px}
.names{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;list-style:none;padding:0;margin:0}
.names li{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:16px}.names b{display:block;font:700 18px Archivo,sans-serif;font-stretch:90%}.names span{font-size:14px;color:var(--mute)}
.names li:first-child{background:var(--ink);color:#fff;border-color:var(--ink)}.names li:first-child span{color:#c3c8cd}.names li:first-child b{color:var(--hv)}
.same{margin-top:20px;font-size:17px;max-width:760px}
.uses{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;list-style:none;padding:0;margin:0}
.uses li{border-top:4px solid var(--ink);background:var(--paper);padding:16px 16px 18px}.uses h3{font-size:19px;margin-bottom:6px}.uses p{margin:0;font-size:15px;color:var(--mute)}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start}
table.sp{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:8px;overflow:hidden;font-size:15.5px}
.sp th,.sp td{text-align:left;padding:12px 16px;border-bottom:1px solid var(--line);vertical-align:top}.sp th{width:42%;font-weight:600;background:#faf8f3}
.sp tr:last-child th,.sp tr:last-child td{border-bottom:0}.sp td b{font-size:18px}
.chk{list-style:none;padding:0;margin:0}.chk li{position:relative;padding:10px 0 10px 32px;border-bottom:1px solid var(--line)}
.chk li::before{content:"";position:absolute;left:0;top:13px;width:18px;height:18px;border-radius:3px;background:var(--hv)}
.chk li::after{content:"";position:absolute;left:5px;top:16px;width:8px;height:5px;border-left:2.5px solid var(--ink);border-bottom:2.5px solid var(--ink);transform:rotate(-45deg)}
.no li::before{background:var(--line)}.no li::after{content:"×";border:0;transform:none;left:0;top:13px;width:18px;height:18px;font:700 16px/18px Inter,sans-serif;text-align:center;color:var(--ink)}
.map{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:8px}.maplg{margin:4px 8px 6px;font-size:14px;color:var(--mute)}
.maplg i{display:inline-block;width:14px;height:14px;border-radius:50%;vertical-align:-2px;margin:0 6px 0 0;background:#ffb80070}.maplg i.z2{margin-left:14px;background:#ffb80024;border:1.5px dashed var(--ink)}
.alist{columns:2;column-gap:24px;padding:0;margin:0;list-style:none}.alist li{break-inside:avoid;margin-bottom:14px;font-size:15px;color:var(--mute)}.alist b{display:block;color:var(--ink)}
.steps3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;counter-reset:s;list-style:none;padding:0;margin:0}
.steps3 li{counter-increment:s;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:20px}
.steps3 li::before{content:counter(s);display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--hv);font:800 20px Archivo,sans-serif;margin-bottom:10px}
.steps3 p{margin:0;color:var(--mute);font-size:15px}
.faq details{background:var(--card);border:1px solid var(--line);border-radius:8px;margin-bottom:10px}
.faq summary{cursor:pointer;padding:16px 48px 16px 18px;font-weight:600;position:relative;list-style:none}.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:18px;top:12px;font:700 24px Inter,sans-serif}.faq details[open] summary::after{content:"–"}
.faq details p{margin:0;padding:0 18px 16px;color:var(--mute)}
.end{background:var(--hv);padding:clamp(40px,5vw,64px) 0}.end .w{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px}.end h2{margin:0;max-width:20ch}
.end .cta{display:flex;gap:12px;flex-wrap:wrap}
footer{background:var(--ink);color:#c3c8cd;padding:40px 0 96px;font-size:15px}footer .w{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr) minmax(0,1fr);gap:28px}
footer h3{color:#fff;font-size:17px}footer ul{list-style:none;padding:0;margin:0}footer li{margin:6px 0}footer a{color:#e5e8eb}footer a:hover{color:var(--hv)}
footer .cp{grid-column:1/-1;border-top:1px solid #333a41;padding-top:16px;font-size:13.5px}
.mb{position:fixed;left:0;right:0;bottom:0;z-index:40;display:none;grid-template-columns:1fr 1fr 1.2fr;gap:1px;background:var(--ink);border-top:1px solid #333a41}
.mb a{display:flex;align-items:center;justify-content:center;gap:6px;min-height:56px;color:#fff;font-weight:700;text-decoration:none;background:var(--ink)}.mb a.q2{background:var(--hv);color:var(--ink)}.mb svg{width:20px;height:20px}
.crumb{font-size:13.5px;color:#aeb4ba;margin:0 0 14px}.crumb a{color:#e5e8eb}
@media(max-width:980px){.hero .w,.two{grid-template-columns:minmax(0,1fr)}.names,.uses{grid-template-columns:repeat(2,minmax(0,1fr))}footer .w{grid-template-columns:minmax(0,1fr)}}
@media(max-width:720px){.tact .btn.ln,.tact .tl{display:none}.hero .cta,.hero figure{display:none}.hero p.lead{font-size:16.5px}.mb{display:grid}.steps3{grid-template-columns:minmax(0,1fr)}.facts b{font-size:24px}.brand span{display:none}}
@media(max-width:480px){.chips,.r2{grid-template-columns:minmax(0,1fr)}.hgt{grid-template-columns:120px minmax(0,1fr)}.names,.uses{grid-template-columns:minmax(0,1fr)}.alist{columns:1}.facts span{font-size:12.5px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
"""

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
        o.append(f'<optgroup label="{esc(g)}">' + "".join(f'<option value="{esc(l)}" data-z="{z}">{esc(l)}</option>' for l, z in items) + "</optgroup>")
    return "".join(o)


def quote_form():
    chips = "".join(f'<label><input type="radio" name="job" value="{esc(j)}">{esc(j)}</label>' for j in JOBS)
    return f"""<div class="q" id="quote">
<div class="qh"><h2>Get your price</h2><span id="stepn">Step 1 of 4</span></div>
<div class="prog" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></div>
<form class="qb" id="qf" novalidate>
<input class="hp" name="website" id="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<fieldset class="step" data-s="1"><legend>What's the work?</legend><div class="chips" id="jobs">{chips}</div><span class="err" id="e1" role="alert"></span></fieldset>
<fieldset class="step" data-s="2" hidden><legend>How high do you need to reach?</legend>
 <div class="hgt"><svg id="bld" viewBox="0 0 170 230" role="img" aria-label="Building height compared with the lift's reach"></svg>
 <div><label class="fl" for="flr">Building floors (if you don't know metres)</label><input type="range" id="flr" min="1" max="10" step="1" value="3">
 <div class="big" id="hout">3 floors <small>≈ 11 m</small></div>
 <label class="f" style="margin:12px 0 0">Or enter metres <span class="opt">(optional)</span><input id="hm" inputmode="decimal" placeholder="Example: 9"></label></div></div>
 <div class="fit" id="fit" role="status"></div></fieldset>
<fieldset class="step" data-s="3" hidden><legend>Where and when?</legend>
 <label class="f">Site area<select id="ar">{_areas_select()}</select></label><span class="err" id="e3" role="alert"></span>
 <label class="f">Site address or landmark <span class="opt">(optional)</span><input id="st" autocomplete="street-address" placeholder="Plot / road / landmark"></label>
 <div class="r2"><label class="f">Start date<input type="date" id="dt"></label>
 <div class="f" style="font-size:14px;font-weight:600">Number of days<div class="days"><button type="button" id="dm" aria-label="Fewer days">−</button><output id="dv" aria-live="polite">1 day</output><button type="button" id="dp" aria-label="More days">+</button></div></div></div></fieldset>
<fieldset class="step" data-s="4" hidden><legend>Where should we send your quote?</legend>
 <label class="f">Your name<input id="nm" autocomplete="name"></label>
 <label class="f">Mobile number<input id="ph" type="tel" inputmode="tel" autocomplete="tel" placeholder="98XXXXXXXX"></label>
 <label class="f">Company <span class="opt">(optional)</span><input id="co" autocomplete="organization"></label>
 <label class="f">Anything else? <span class="opt">(optional)</span><textarea id="nt" placeholder="Power lines nearby, gate pass, night work…"></textarea></label>
 <span class="err" id="e4" role="alert"></span></fieldset>
<div class="est" id="estbox"><div><small>Estimated rent, with operator</small><b id="est">₹{RATE:,}</b><p id="estn">Per day, 8-hour shift, in Navi Mumbai.</p></div></div>
<div class="nav"><button type="button" class="btn ln" id="bk" hidden>Back</button><button type="submit" class="btn hv" id="nx">Next</button></div>
<p class="fine">No payment now. We call to confirm the date, site and final price. Your details are used only for this enquiry (<a href="privacy-policy__EXT__">privacy policy</a>).</p>
</form>
<div class="qb done" id="done" hidden tabindex="-1"><h3 id="dh">Request received</h3><p id="dp2">We'll call you to confirm availability and the final price. For a faster reply, send it on WhatsApp now.</p>
<ul id="sum"></ul><a class="btn wa" id="wa2" href="#">{ICON["wa"]}Send on WhatsApp</a><a class="btn ln" href="tel:{PHONE}">{ICON["phone"]}Call {PHONE_TXT}</a>
<button type="button" class="btn ln" id="again" style="margin-top:8px;width:100%">Edit details</button></div>
</div>"""


SCRIPT = r"""<script>
(()=>{
const $=id=>document.getElementById(id),WA='__WA__',RATE=__RATE__,MAXH=__MAXH__,DEPLOY=__DEPLOY__,CONV=__CONV__,KW=__KW__,MAIN=__MAIN__;
const inr=n=>'₹'+n.toLocaleString('en-IN');
const track=(e,p)=>{try{(window.dataLayer=window.dataLayer||[]).push(Object.assign({event:e,lead_type:'boom_lift'},p||{}));
 if(CONV&&window.gtag&&['generate_lead','contact_call','contact_whatsapp'].includes(e))gtag('event','conversion',{send_to:CONV});}catch(x){}};
// Keep the Google Ads click id (90 days) so each enquiry email shows it came from an ad.
const qs=new URLSearchParams(location.search);let ad={};
try{ad=JSON.parse(localStorage.getItem('bl_ad')||'{}');if(ad.t&&Date.now()-ad.t>7776e6)ad={};}catch(x){}
for(const k of ['gclid','gbraid','wbraid','utm_source','utm_campaign','utm_term'])if(qs.get(k))ad[k]=qs.get(k).slice(0,150);
if(qs.get('gclid')||qs.get('gbraid')||qs.get('wbraid')||qs.get('utm_source')){ad.t=Date.now();try{localStorage.setItem('bl_ad',JSON.stringify(ad))}catch(x){}}
// Headline matches the search word (fixed phrases only, never the raw text)
if(MAIN){const term=((qs.get('kw')||qs.get('utm_term')||'')+'').toLowerCase().replace(/[^a-z ]/g,' ');
 for(const [k,v] of KW)if(term.includes(k)){$('kw').textContent=v;document.title=document.title.replace('Boom Lift',v);break;}}
const waMsg=t=>`https://wa.me/${WA}?text=${encodeURIComponent(t)}`;
for(const a of document.querySelectorAll('a.wa1'))a.href=waMsg('Hello, I want to rent a boom lift. ');
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const h=a.getAttribute('href')||'';
 if(h.startsWith('tel:'))track('contact_call');else if(h.includes('wa.me'))track('contact_whatsapp');});
const nav=$('nav'),menu=$('menu'),ddb=$('ddb'),ddp=$('ddp');
if(menu&&nav){menu.addEventListener('click',()=>{const o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o)});
 nav.addEventListener('click',e=>{if(e.target.tagName==='A'){nav.classList.remove('open');menu.setAttribute('aria-expanded',false)}});}
if(ddb&&ddp){const setDD=o=>{ddb.setAttribute('aria-expanded',o);ddp.hidden=!o};ddb.addEventListener('click',()=>setDD(ddp.hidden));
 document.addEventListener('click',e=>{if(!e.target.closest('.dd'))setDD(false)});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!ddp.hidden){setDD(false);ddb.focus()}});}
// ---- quote wizard ----
let step=1,days=1;const N=4,f=$('qf');
const job=()=>{const c=f.querySelector('input[name=job]:checked');return c?c.value:''};
const hM=()=>{const m=parseFloat(($('hm').value||'').replace(',','.'));return m>0&&m<200?Math.round(m*10)/10:Math.round(+$('flr').value*3.2+1.5)};
const zone=()=>{const o=$('ar').selectedOptions[0];return o&&o.dataset.z||''};
function draw(){const m=hM(),s=7,base=220,bh=Math.min(m,30)*s,reach=MAXH*s,ok=m<=MAXH;
 const fl=Math.max(1,Math.round((m-1.5)/3.2)),rows=[];for(let i=1;i<fl&&i<10;i++)rows.push(`<line x1="100" x2="160" y1="${base-i*bh/fl}" y2="${base-i*bh/fl}" stroke="#9aa6b2"/>`);
 $('bld').innerHTML=`<rect x="100" y="${base-bh}" width="60" height="${bh}" fill="#c9d3dc" stroke="#6b7783"/>${rows.join('')}
 <line x1="4" x2="166" y1="${base-reach}" y2="${base-reach}" stroke="#14171a" stroke-dasharray="4 3"/><text x="6" y="${base-reach-5}" font-size="11" font-family="Inter,sans-serif" fill="#14171a">Lift reach ${MAXH} m</text>
 <rect x="8" y="${base-26}" width="62" height="18" rx="2" fill="#ffb800"/><rect x="58" y="${base-36}" width="16" height="28" rx="2" fill="#ffb800"/><circle cx="22" cy="${base-6}" r="6" fill="#14171a"/><circle cx="60" cy="${base-6}" r="6" fill="#14171a"/>
 <line x1="30" y1="${base-28}" x2="${ok?90:92}" y2="${base-Math.min(m,MAXH)*s+14}" stroke="#14171a" stroke-width="5" stroke-linecap="round"/>
 <rect x="${ok?82:84}" y="${base-Math.min(m,MAXH)*s}" width="16" height="12" fill="none" stroke="#14171a" stroke-width="2.5"/>
 <line x1="0" x2="170" y1="${base}" y2="${base}" stroke="#14171a" stroke-width="2"/>`;
 $('hout').innerHTML=($('hm').value?`${m} m`:`${$('flr').value} floor${$('flr').value>1?'s':''} <small>≈ ${m} m</small>`);
 const ft=$('fit');ft.classList.toggle('no',!ok);ft.textContent=ok?`Our ${MAXH} m lift reaches this height.`:`That's above our ${MAXH} m lift. Send the request anyway – we'll arrange a taller lift and quote on call.`;}
function est(){const z=zone(),m=hM(),d=days,t=RATE*d,dl=d>1?`${d} days`:'1 day';let b,n;
 if(m>MAXH){b='Price on call';n=`Above ${MAXH} m we arrange a suitable lift and quote after checking your site.`;}
 else if(z==='far'){b=inr(t)+' + transport';n=`${dl} × ${inr(RATE)}, 8 hrs/day, operator included. Transport is quoted by distance from Taloja.`;}
 else if(z==='out'){b='Price on call';n='Outside our usual area. Tell us the site and we will check.';}
 else{b=inr(t);n=`${dl} × ${inr(RATE)}, 8 hrs/day, operator included${z?'':', in Navi Mumbai'}.`;}
 $('est').textContent=b;$('estn').textContent=n;return b;}
function show(n){step=n;for(const s of f.querySelectorAll('.step'))s.hidden=+s.dataset.s!==n;
 document.querySelectorAll('.prog i').forEach((x,i)=>x.classList.toggle('on',i<n));$('stepn').textContent=`Step ${n} of ${N}`;
 $('bk').hidden=n===1;$('nx').textContent=n===N?'Get my quote':'Next';if(n===2)draw();}
function bad(id,eid,msg){const el=$(id);el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',eid);$(eid).textContent=msg;el.focus();return false;}
function clear(){for(const el of f.querySelectorAll('[aria-invalid]'))el.removeAttribute('aria-invalid');for(const e of f.querySelectorAll('.err'))e.textContent='';}
function valid(){clear();
 if(step===1&&!job()){$('e1').textContent='Choose the type of work.';f.querySelector('input[name=job]').focus();return false;}
 if(step===3&&!$('ar').value)return bad('ar','e3','Choose the site area.');
 if(step===4){if(!$('nm').value.trim())return bad('nm','e4','Enter your name.');
  if($('ph').value.replace(/\D/g,'').replace(/^91(?=\d{10}$)/,'').length!==10)return bad('ph','e4','Enter a 10-digit mobile number.');}
 return true;}
f.addEventListener('change',e=>{clear();if(e.target.name==='job'&&step===1)setTimeout(()=>{if(valid())show(2)},180);est();});
$('flr').addEventListener('input',()=>{$('hm').value='';draw();est();});$('hm').addEventListener('input',()=>{draw();est();});
$('ar').addEventListener('change',est);
const setD=d=>{days=Math.max(1,Math.min(30,d));$('dv').textContent=days+(days>1?' days':' day');est();};
$('dm').onclick=()=>setD(days-1);$('dp').onclick=()=>setD(days+1);
const today=new Date(Date.now()+330*6e4).toISOString().slice(0,10);$('dt').min=today;
$('bk').onclick=()=>{clear();show(step-1);};
f.addEventListener('submit',ev=>{ev.preventDefault();if(!valid())return;if(step<N){show(step+1);const fs=f.querySelector(`.step[data-s="${step}"] input,.step[data-s="${step}"] select`);if(fs&&step>2)fs.focus();return;}
 const d={name:$('nm').value.trim(),phone:$('ph').value.trim(),company:$('co').value.trim(),job:job(),height:hM()+' m',area:$('ar').value,
  site:$('st').value.trim(),date:$('dt').value,days:String(days),notes:$('nt').value.trim(),estimate:est(),page:location.pathname,
  gclid:ad.gclid||ad.gbraid||ad.wbraid||'',campaign:[ad.utm_source,ad.utm_campaign,ad.utm_term].filter(Boolean).join(' / '),website:$('hp').value};
 const msg=['Hello, I want to rent a boom lift.','Work: '+d.job,'Height: '+d.height,'Area: '+d.area,d.site&&'Site: '+d.site,d.date&&'From: '+d.date,'Days: '+d.days,'Estimate shown: '+d.estimate,'Name: '+d.name,'Phone: '+d.phone,d.company&&'Company: '+d.company,d.notes&&'Notes: '+d.notes].filter(Boolean).join('\n');
 $('wa2').href=waMsg(msg);
 const nx=$('nx');nx.disabled=true;nx.textContent='Sending…';
 const sent=DEPLOY?fetch('lift-quote.php',{method:'POST',body:new URLSearchParams(d)}).then(r=>r.ok?r.json():{ok:false}).catch(()=>({ok:false})):Promise.resolve({ok:true});
 sent.then(r=>{nx.disabled=false;nx.textContent='Get my quote';track('generate_lead',{service:'Boom lift rental',job:d.job,area:d.area});
  if(!(r&&r.ok)){$('dh').textContent='Send it on WhatsApp';$('dp2').textContent="We couldn't email your request. Send it on WhatsApp below (your details are filled in) or call us.";}
  const rows=[['Work',d.job],['Height',d.height],['Area',d.area],['Days',d.days],['Estimate',d.estimate]];
  $('sum').replaceChildren(...rows.map(([k,v])=>{const li=document.createElement('li'),a=document.createElement('span'),b=document.createElement('b');a.textContent=k;b.textContent=v;li.append(a,b);return li;}));
  f.hidden=true;document.querySelector('.prog').style.visibility='hidden';$('stepn').textContent='Done';$('done').hidden=false;$('done').focus();});
});
$('again').onclick=()=>{$('done').hidden=true;f.hidden=false;document.querySelector('.prog').style.visibility='';show(4);};
for(const a of document.querySelectorAll('a[href="#quote"]'))a.addEventListener('click',()=>setTimeout(()=>{const c=f.querySelector('.step:not([hidden]) input,.step:not([hidden]) select');if(c)c.focus({preventScroll:true})},450));
show(1);est();
$('yr').textContent=new Date().getFullYear();
})();
</script>"""


def page_html(p, ext, mode, PG, header=None):
    canon = SITE + p["slug"] + ".php"
    home = "/" if mode == "deploy" else "index.html"
    faq = p["faq"] + COMMON_FAQ
    others = [x for x in PAGES if x["slug"] != p["slug"]]
    conv = LIFT_ADS_CONVERSION or PG.ADS_CONVERSION
    ld = [
        {"@type": "Service", "@id": canon + "#service", "name": f"{p['kw']} on rent", "serviceType": "Boom lift rental with operator",
         "alternateName": ["Boom lift on rent", "Hydraulic ladder on rent", "Sky lift on rent", "Cherry picker hire", "Man lift on rent"],
         "description": p["meta"], "url": canon, "provider": {"@id": SITE + "#business"},
         "areaServed": ["Navi Mumbai", "Panvel", "Thane", "Kalyan", "Dombivli", "Bhiwandi", "Ambernath", "Badlapur", "Mumbai", "Raigad"],
         "offers": {"@type": "Offer", "priceCurrency": "INR", "price": RATE, "description": "Per day, 8-hour shift, with operator, inside Navi Mumbai",
                    "priceSpecification": {"@type": "UnitPriceSpecification", "price": RATE, "priceCurrency": "INR", "unitText": "DAY"}}},
        {"@type": "Electrician", "@id": SITE + "#business", "name": "Safeline Electricals", "url": SITE, "telephone": "+91-9372156520",
         "address": {"@type": "PostalAddress", "streetAddress": "Plot No. ISP-10, MIDC Taloja Industrial Area", "addressLocality": "Navi Mumbai",
                     "addressRegion": "Maharashtra", "postalCode": "410208", "addressCountry": "IN"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
                                                        {"@type": "ListItem", "position": 2, "name": f"{p['kw']} on rent", "item": canon}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]
    tags = ""
    if mode == "deploy":
        if PG.ADS_ID:  # Ads tag without the site-wide page-view conversion; conversions fire on leads only
            tags += (f'\n<script async src="https://www.googletagmanager.com/gtag/js?id={PG.ADS_ID}"></script>'
                     f"\n<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{PG.ADS_ID}');</script>")
        if PG.GTM_ID:
            tags += (f"\n<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{PG.GTM_ID}');</script>")
    h1 = (f'Rent a <em id="kw">{esc(p["kw"])}</em> in Navi Mumbai, Thane, Mumbai &amp; Raigad' if p.get("main")
          else f'<em>{esc(p["kw"])}</em> on Rent in Navi Mumbai, Thane, Mumbai &amp; Raigad')
    names = "".join(f"<li><b>{esc(a)}</b><span>{esc(b)}</span></li>" for a, b in NAMES)
    uses = "".join(f"<li><h3>{esc(a)}</h3><p>{esc(b)}</p></li>" for a, b in USES)
    faqh = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    alist = "".join(f'<li><b>{esc(g)}</b>{esc(", ".join(l.split(" (")[0] for l, _ in items))}</li>' for g, items in AREAS if g != "Other")
    script = (SCRIPT.replace("__WA__", WA).replace("__RATE__", str(RATE)).replace("__MAXH__", str(MAX_H))
              .replace("__DEPLOY__", "true" if mode == "deploy" else "false").replace("__CONV__", json.dumps(conv if mode == "deploy" else ""))
              .replace("__KW__", json.dumps(KW_MAP)).replace("__MAIN__", "true" if p.get("main") else "false"))
    body = f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["meta"])}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="Safeline Electricals">
<meta property="og:title" content="{esc(p["title"])}"><meta property="og:description" content="{esc(p["meta"])}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}img/photos/stock/boom-lift-lighting-service.jpg">
<meta name="geo.region" content="IN-MH"><meta name="geo.placename" content="Navi Mumbai">{tags}
<link rel="icon" href="img/emblem.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..100,700..800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#quote">Skip to the quote form</a>
{header or f'''<header class="top"><div class="w">
 <div class="brand"><a href="{home}"><img src="img/logo-header.png" alt="Safeline Electricals – home" width="120" height="42"></a><a class="bl" href="rent-boom-lift{ext}"><span>Rent a Boom Lift<small>by Safeline Electricals, Taloja</small></span></a></div>
 <div class="tact"><a class="tl" href="tel:{PHONE}" style="font-weight:700;text-decoration:none">{PHONE_TXT}</a><a class="btn ln" href="tel:{PHONE}">{ICON["phone"]}Call</a><a class="btn hv" href="#quote">Get price</a></div>
</div></header>'''}
<div class="stripe" aria-hidden="true"></div>
<main>
<section class="hero"><div class="w">
 <div>
  <p class="crumb"><a href="{home}">Safeline Electricals</a> › {esc(p["kw"])} on rent</p>
  <span class="kick">{esc(p["kicker"])}</span>
  <h1>{h1}</h1>
  <p class="lead">{esc(p["intro"])}</p>
  <div class="facts"><div><b>{MAX_H} m</b><span>working height</span></div><div><b>₹{RATE // 1000}k</b><span>per day in Navi Mumbai</span></div><div><b>+ crew</b><span>trained operator included</span></div></div>
  <div class="cta"><a class="btn hv" href="#quote">{ICON["calc"]}Get instant price</a><a class="btn wa wa1" href="https://wa.me/{WA}">{ICON["wa"]}WhatsApp</a><a class="btn ln" href="tel:{PHONE}">{ICON["phone"]}{PHONE_TXT}</a></div>
  <figure><img src="img/photos/stock/boom-lift-lighting-service.jpg" alt="Truck-mounted boom lift with a worker in the basket servicing a street light" width="120" height="160" loading="eager">
  <figcaption><b>Truck-mounted, drives from job to job</b>Sets up on outriggers in minutes. No scaffolding to put up or take down. (Representative image)</figcaption></figure>
 </div>
 {quote_form().replace("__EXT__", ext)}
</div></section>

<section class="b"><div class="w">
 <div class="sh"><p class="lab">Not sure what it's called?</p><h2>One machine, many names</h2><p>People search for this machine under many names. They all mean the same thing: a basket on a hydraulic arm that lifts people safely to the work.</p></div>
 <ul class="names">{names}</ul>
 <p class="same">{esc(p["alias"])}</p>
</div></section>

<section class="b alt"><div class="w">
 <div class="sh"><p class="lab">What people hire it for</p><h2>Work at height, without scaffolding</h2><p>A boom lift drives to each work point and sets up in minutes. A scaffold has to be built, moved and taken down.</p></div>
 <ul class="uses">{uses}</ul>
</div></section>

<section class="b"><div class="w two">
 <div><p class="lab">Machine and rate</p><h2>Specs and pricing</h2>
 <table class="sp">
 <tr><th>Working height</th><td><b>{MAX_H} m</b> (about 4 floors)</td></tr>
 <tr><th>Type</th><td>Truck-mounted boom lift with basket, diesel</td></tr>
 <tr><th>Basket</th><td>1–2 people with hand tools</td></tr>
 <tr><th>Operator</th><td>Included with every booking</td></tr>
 <tr><th>Navi Mumbai, Panvel, Taloja</th><td><b>₹{RATE:,} / day</b><br>8-hour shift</td></tr>
 <tr><th>Thane, Mumbai, Kalyan, Ambernath, Badlapur, Raigad</th><td>₹{RATE:,} / day + transport, quoted by distance</td></tr>
 <tr><th>Need more than {MAX_H} m?</th><td>Ask us. We arrange a suitable lift.</td></tr>
 </table></div>
 <div><p class="lab">Before you book</p><h2>What we need at the site</h2>
 <ul class="chk"><li>A road the truck can drive in on, up to the work point</li><li>Firm, level ground for the outriggers (no soft soil or weak slab)</li><li>Space to set up beside the work point</li><li>Tell us about overhead power lines nearby</li><li>Gate pass, safety induction or work permit, if your site needs one</li></ul>
 <h3 style="margin-top:28px">When it's the wrong machine</h3>
 <ul class="chk no"><li>Lifting heavy material: that's a crane job</li><li>Tight indoor spaces: a scissor or spider lift fits better</li><li>Weeks of work in one fixed spot: scaffolding may cost less</li></ul></div>
</div></section>

<section class="b alt"><div class="w two">
 <div><p class="lab">Service area</p><h2>Navi Mumbai to Badlapur, Mumbai to Alibag</h2><p style="color:var(--mute);font-size:17px">We run from Taloja MIDC and cover about 55 km around it. Inside Navi Mumbai the rate is flat. Further out, we add transport based on distance.</p>
 <ul class="alist">{alist}</ul></div>
 <div class="map">{MAP}<p class="maplg"><i class="z1"></i>Flat ₹{RATE:,}/day zone <i class="z2"></i>About 55 km service area (transport extra)</p></div>
</div></section>

<section class="b"><div class="w">
 <div class="sh"><p class="lab">How booking works</p><h2>Booked in three steps</h2></div>
 <ol class="steps3"><li><h3>Get your price</h3><p>Fill in the form above or WhatsApp us the work, height, site and date.</p></li>
 <li><h3>We confirm</h3><p>We call to check the site and date, then confirm the final price including any transport.</p></li>
 <li><h3>Lift arrives</h3><p>The truck and operator reach your site on the day, set up and work the shift.</p></li></ol>
</div></section>

<section class="b alt"><div class="w two">
 <div><p class="lab">Who runs it</p><h2>Run by a licensed electrical contractor</h2>
 <p style="font-size:17px">The lift is owned and run by <a href="{home}">Safeline Electricals</a>, a Government-licensed A-Class electrical contractor at MIDC Taloja since 1997. Our crew works near live electrical lines every day, which matters most when your work is close to power cables.</p>
 <p style="color:var(--mute)">More detail: <a href="truck-mounted-boom-lift-rental-service-for-industrial{ext}">truck-mounted boom lift service</a> · <a href="guide-truck-mounted-boom-lift-safety-uses{ext}">boom lift safety and uses guide</a></p></div>
 <div class="faq"><h2 style="font-size:32px">Questions</h2>{faqh}</div>
</div></section>

<section class="end"><div class="w"><h2>Need a lift this week? Get your price now.</h2>
 <div class="cta"><a class="btn" href="#quote">Get instant price</a><a class="btn ln" href="tel:{PHONE}">{ICON["phone"]}{PHONE_TXT}</a></div></div></section>
</main>
<footer><div class="w">
 <div><h3>Rent a Boom Lift</h3><p>Safeline Electricals, Plot No. ISP-10, MIDC Taloja Industrial Area, Navi Mumbai 410208.<br><a href="tel:{PHONE}">{PHONE_TXT}</a> · <a href="mailto:safelineelectricals@gmail.com">safelineelectricals@gmail.com</a></p></div>
 <div><h3>Also called</h3><ul>{"".join(f'<li><a href="{x["slug"]}{ext}">{esc(x["kw"])} on rent</a></li>' for x in PAGES)}</ul></div>
 <div><h3>Safeline Electricals</h3><ul><li><a href="{home}">Electrical contracting</a></li><li><a href="services{ext}">All services</a></li><li><a href="contact{ext}">Contact</a></li><li><a href="privacy-policy{ext}">Privacy policy</a></li></ul></div>
 <p class="cp">© <span id="yr">2026</span> Safeline Electricals. Photos marked "representative image" are stock photos.</p>
</div></footer>
<nav class="mb" aria-label="Quick contact"><a href="tel:{PHONE}">{ICON["phone"]}Call</a><a class="wa1" href="https://wa.me/{WA}">{ICON["wa"]}WhatsApp</a><a class="q2" href="#quote">Get price</a></nav>
{script}
</body>
</html>"""
    return body


def build(out, ext, mode, PG, header=None):
    """Write the boom lift pages into `out`. Returns the page slugs (for the sitemap).
    `header` is the main site's header HTML (from build.py), so these pages share its navigation."""
    if header:
        header = (header.replace("<header>", '<header class="site">', 1)
                  .replace('href="#contact" data-svc=""', 'href="#quote"'))
    for p in PAGES:
        with open(os.path.join(out, p["slug"] + ext), "w", encoding="utf-8") as fh:
            fh.write(page_html(p, ext, mode, PG, header))
    if mode == "deploy":
        shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lift-quote.php"), out)
    return [p["slug"] for p in PAGES]
