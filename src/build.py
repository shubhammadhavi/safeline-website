"""Builds the Safeline Electricals site.
   python3 build.py preview  -> out_preview/ (.html links, for the artifact preview)
   python3 build.py deploy   -> out_deploy/  (.php file names = same URLs as the live site)"""
import sys, os, re, json, shutil, html, urllib.parse
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(__file__))
from services import S, LOC, GROUPS, REDIRECTS
import pages as PG
import calcs as CL

MODE = sys.argv[1] if len(sys.argv) > 1 else "preview"
EXT = ".php" if MODE == "deploy" else ".html"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site" if MODE == "deploy" else "preview")
SITE = "https://safelineelectricals.com/"
HOME = "/" if MODE == "deploy" else "index.html"
BY = {s["slug"]: s for s in S}
IST = timezone(timedelta(hours=5, minutes=30))
NOW_IST = datetime.now(IST)
TODAY_IST = NOW_IST.strftime("%Y-%m-%d")

def pub_dt(g):
    """When a guide goes live, IST. publish_at='YYYY-MM-DD HH:MM' wins; else publish_date at 00:00."""
    sdt = g.get("publish_at") or (g.get("publish_date", "2026-12-01") + " 00:00")
    return datetime.strptime(sdt, "%Y-%m-%d %H:%M").replace(tzinfo=IST)

def pub_ts(g): return int(pub_dt(g).timestamp())

# Newest first; ties broken by position in PG.GUIDES so the order is stable.
ALL_GUIDES = [g for _, g in sorted(((i, g) for i, g in enumerate(PG.GUIDES)),
                                   key=lambda x: (pub_dt(x[1]), x[0]), reverse=True)]
PUB_GUIDES = [g for g in ALL_GUIDES if pub_dt(g) <= NOW_IST]      # live at build time
FUTURE_GUIDES = [g for g in ALL_GUIDES if pub_dt(g) > NOW_IST]    # revealed later by PHP
# Deploy writes every guide page and lets PHP decide; preview shows only what is live now.
BUILD_GUIDES = ALL_GUIDES if MODE == "deploy" else PUB_GUIDES

def php_gate_card(g, html_):
    """Wrap a listing card so it only appears from its publish time."""
    if MODE != "deploy" or pub_dt(g) <= NOW_IST: return html_
    return "<?php if (time() >= %d) { ?>%s<?php } ?>" % (pub_ts(g), html_)
PHOTO = {"amc-electrical-contractors-navi-mumbai":"stock/switchgear","electrical-substation-installation-navi-mumbai":"stock/substation-yard",
 "liasoning-work-MSEDCL-PWD-navi-mumbai":"stock/engineers-drawings","msedcl-load-sanction-navi-mumbai":"stock/transformer-yard","electrical-inspector-approval-navi-mumbai":"stock/site-survey",
 "transformer-installation-navi-mumbai":"stock/transformer-yard","earthing-system-installation-navi-mumbai":"stock/concrete-work","lt-panels-supplying-navi-mumbai":"stock/switchgear",
 "cable-tray-laying-installation-in-navi-mumbai":"cable-tray","street-light-pole-light-installation-navi-mumbai":"light-pole",
 "truck-mounted-boom-lift-rental-service-for-industrial":"boom-lift","high-mast-lighting":"high-mast","ht-lt-cable-upto-33kv":"electrician",
 "22-11-kv-rmu":"switchgear","ht-joint-kit":"panel-testing","kiosk":"control-panel","dg-set":"dg-set","overhead-line-works":"linemen",
 "ev-charger-installation-navi-mumbai":"stock/ev-charger-station.jpg"}
# Captions under the service-page photos: say what each photo actually shows (stock photos,
# so no claim that they are Safeline projects). Keyed by the PHOTO value.
PHOTO_CAP = {
 "stock/switchgear": "LT switchgear panels with air circuit breakers in an electrical room",
 "stock/substation-yard": "Outdoor substation with a power transformer, HT bushings and steel gantry",
 "stock/engineers-drawings": "Engineers reviewing drawings at a construction site",
 "stock/transformer-yard": "Oil-filled power transformer with radiators at a substation",
 "stock/site-survey": "Surveyor using a total station on a project site",
 "stock/concrete-work": "Workers placing concrete over steel reinforcement on site",
 "cable-tray": "Cable trays run along a ceiling alongside service pipes",
 "light-pole": "Tall lighting pole with a ring of LED floodlights",
 "boom-lift": "Workers at height on a boom lift platform",
 "high-mast": "High mast lighting tower with a ring of floodlights",
 "electrician": "Electrician in a hard hat testing a wall-mounted connection with a meter",
 "switchgear": "Control cabinets with DIN-rail modules and wiring",
 "panel-testing": "Electrician testing contactors in a control panel with a meter probe",
 "control-panel": "Industrial control panel with PLC, drives and terminal blocks",
 "dg-set": "Diesel generator set with its outdoor distribution panel",
 "linemen": "Linemen working on an overhead line pole with a pole-mounted transformer",
 "stock/ev-charger-station.jpg": "Public EV fast-charging station with cars charging",
}
GPHOTO = {"Substations & HT":"stock/substation-yard","LT & building services":"stock/switchgear","Maintenance & approvals":"stock/engineers-drawings","Lighting & equipment":"high-mast"}
src = open(os.path.join(os.path.dirname(__file__), "src_index.html"), encoding="utf-8").read()

def u(slug): return slug + EXT
def cut(start, end, s=src, incl=True):
    i = s.index(start); j = s.index(end, i) + len(end)
    return s[i:j]
def fill(txt): return re.sub(r"\{u:([^}]+)\}", lambda m: u(m.group(1)), txt).replace("{x}", EXT)
esc = html.escape

STYLE = cut("<style>", "</style>")[len("<style>"):-len("</style>")]
STYLE = STYLE.replace(".sgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))", ".sgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))")
STYLE += """
.gal{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:18px 0 0;padding:0;list-style:none}
.cl-logos{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:12px;margin-top:26px;list-style:none;padding:0}
.cl-logos li{background:#fff;border:1px solid var(--line);border-radius:8px;padding:10px 14px;display:flex;align-items:center;justify-content:center;min-height:72px}
.cl-logos img{max-width:100%;max-height:48px;width:auto;height:auto;object-fit:contain;display:block}
.gal figure{margin:0}.gal img{display:block;width:100%;height:auto;aspect-ratio:8/5;object-fit:cover;border-radius:8px}
.gal figcaption{font-size:14px;color:var(--mute);margin-top:6px}
@media(max-width:860px){.gal{grid-template-columns:repeat(2,minmax(0,1fr))}}
.hero .sub{font:600 clamp(18px,2vw,22px) Archivo,sans-serif;color:var(--acc2);margin:-4px 0 14px}
.dir .mono{color:#fff}
footer .wrap:first-child{grid-template-columns:minmax(0,1.2fr) minmax(0,1.3fr) minmax(0,.8fr) minmax(0,1fr)}
@media(max-width:960px){footer .wrap:first-child{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){footer .wrap:first-child{grid-template-columns:minmax(0,1fr)}}
.note a{color:var(--acc)}
.prose{max-width:760px}.prose h2{font-size:clamp(22px,2.4vw,28px);margin-top:1.6em}.prose ul{padding-left:20px}.prose li{margin:6px 0}.prose a{color:var(--acc)}
.prose table{margin:12px 0 18px}.meta{color:var(--mute);font-size:15px;margin:0}
.src{margin-top:2em;padding-top:1em;border-top:1px solid var(--line);font-size:15px}.src li{overflow-wrap:anywhere}
.ctabox{margin-top:2em;background:var(--gl);border-radius:10px;padding:22px 24px}.ctabox h2{margin-top:0}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:20px}
@media(max-width:860px){.g3{grid-template-columns:minmax(0,1fr)}}
.card2{border:1px solid var(--line);border-radius:10px;padding:22px;background:var(--card)}.card2 h2,.card2 h3{margin-top:0}
.plist{columns:2;column-gap:32px;padding-left:20px}.plist li{break-inside:avoid;margin:6px 0}@media(max-width:600px){.plist{columns:1}}
.plist a{color:var(--acc)}
.dd{position:relative}
.liftcta{margin:18px 0 0}.liftcta a{display:block;max-width:520px;background:#ffb800;color:#14171a;border-radius:8px;padding:14px 18px;text-decoration:none;transition:background-color .2s}
.liftcta a:hover{background:#e6a400}.liftcta b{display:block;font-size:17px}.liftcta span{font-size:14.5px}
.ddb{display:inline-flex;align-items:center;gap:4px;background:none;border:0;font:500 16px Inter,sans-serif;color:inherit;padding:10px 12px;border-radius:6px;cursor:pointer;min-height:44px;transition:background-color .2s,color .2s}
.ddb:hover,.ddb[aria-expanded=true]{background:#eef3ee;color:#173d1e}.chev{transition:transform .2s}.ddb[aria-expanded=true] .chev{transform:rotate(180deg)}
.ddp{position:absolute;top:calc(100% + 8px);left:-120px;width:min(920px,92vw);background:#fff;color:#18201a;border:1px solid #dfe5df;border-radius:10px;box-shadow:0 12px 32px #0000001f;padding:22px 24px;z-index:40}
.ddg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.ddh{font:700 13px Inter,sans-serif;color:#4b5650;margin:0 0 8px}
.ddp ul{list-style:none;margin:0;padding:0}.ddp li a{display:block;padding:6px 0;font-size:15px;font-weight:400;line-height:1.35;white-space:normal;text-decoration:none;color:#18201a;border-radius:4px}
.hslide{position:relative;margin:0;border-radius:10px;overflow:hidden;background:#122416;box-shadow:0 10px 28px rgba(15,42,20,.14)}
.hslide .hs-track{position:relative;aspect-ratio:8/5;width:100%}
.hslide img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .4s ease;display:block}
.hslide img.on{opacity:1;z-index:1}
.hslide .hs-bar{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 14px;background:var(--card);border-top:1px solid var(--line);font-size:13.5px;color:var(--mute)}
.hslide .hs-dots{display:flex;gap:6px;align-items:center;flex-wrap:wrap}
.hslide .hs-dots button{width:8px;height:8px;padding:0;border-radius:50%;border:0;background:var(--line);cursor:pointer;transition:background-color .2s,transform .2s}
.hslide .hs-dots button.on{background:var(--g);transform:scale(1.25)}
.hslide .hs-nav{position:absolute;top:50%;transform:translateY(-50%);z-index:2;width:36px;height:36px;border-radius:50%;border:0;background:rgba(15,42,20,.62);color:#fff;font:700 18px/1 Inter,sans-serif;cursor:pointer;display:grid;place-items:center;opacity:.85;transition:opacity .2s,background-color .2s}
.hslide .hs-nav:hover{opacity:1;background:rgba(15,42,20,.9)}
.hslide .hs-prev{left:10px}.hslide .hs-next{right:10px}
.ddp li a:hover{color:#173d1e;text-decoration:underline}
.ddall{display:inline-block;margin-top:16px;padding-top:14px;border-top:1px solid #dfe5df;width:100%;font-weight:600;color:#173d1e;text-decoration:none}
@media(max-width:1100px){.dd{width:100%}.ddb{width:100%;justify-content:space-between;padding:10px 12px}
 .ddp{position:static;transform:none;width:auto;box-shadow:none;border:0;border-left:2px solid #dfe5df;border-radius:0;padding:4px 0 8px 14px;margin:0 0 6px 12px}
 .ddg{grid-template-columns:minmax(0,1fr);gap:10px}}
.sgroup{margin-top:40px}.sgroup:first-of-type{margin-top:28px}.sgroup>h2{font-size:clamp(22px,2.4vw,28px)}
.scards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:16px}
.scard{position:relative;display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden;transition:border-color .2s,box-shadow .2s}
.scard:hover,.scard:focus-within{border-color:#b9c7b9;box-shadow:0 6px 18px #0000001a}
.scard img{display:block;width:100%;height:auto;aspect-ratio:8/5;object-fit:cover}
.scard div{padding:18px 20px 20px;display:flex;flex-direction:column;flex:1}
.scard h3{font-size:18px;margin-bottom:8px}.scard h3 a{color:var(--ink);text-decoration:none;display:inline-block;min-height:24px}
footer h3 a{display:inline-block;min-height:24px;text-decoration:none}footer h3 a:hover{text-decoration:underline}
.scard h3 a::after{content:"";position:absolute;inset:0}
.scard h3 a:focus-visible{outline:none}.scard:has(a:focus-visible){outline:3px solid #f2b705;outline-offset:2px}
.scard p{color:var(--mute);font-size:15px;margin:0 0 14px}
.scard span{margin-top:auto;font-weight:600;color:var(--acc);font-size:15px}
.scard .scfoot{margin:auto 0 0;display:flex;justify-content:space-between;align-items:center;gap:10px}
.scard .scfoot span{margin-top:0}
.scard .scfoot .gdate{font-weight:400;color:var(--mute);font-size:13.5px}
.scard .meta{display:flex;align-items:center;gap:9px;font-size:13.5px;margin-bottom:10px}
.scard .gtag{background:var(--gl);color:var(--g);border-radius:999px;padding:3px 10px;font:600 12px Inter,sans-serif;letter-spacing:.04em;text-transform:uppercase;white-space:nowrap}
.scard{transition:border-color .2s,box-shadow .2s,transform .2s}
.scard::before{content:"";position:absolute;inset:0 0 auto 0;height:3px;background:var(--g);transform:scaleX(0);transform-origin:left;transition:transform .25s;pointer-events:none;z-index:1}
.scard:hover::before,.scard:focus-within::before{transform:scaleX(1)}
.scard:hover,.scard:focus-within{transform:translateY(-3px)}
.scard:hover h3 a{text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1.5px}
@media(min-width:961px){.scards-blog .scard:first-child{grid-column:span 2}.scards-blog .scard:first-child h3{font-size:24px;line-height:1.3}.scards-blog .scard:first-child p{font-size:16px}.scards-blog .scard:first-child div{padding:24px 26px}}
@media(prefers-reduced-motion:reduce){.scard,.scard::before{transition:none}.scard:hover,.scard:focus-within{transform:none}}
.sjump{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}.sjump a{border:1px solid var(--line);border-radius:999px;padding:8px 14px;text-decoration:none;font-size:15px;min-height:40px;display:inline-flex;align-items:center;transition:background-color .2s}
.sjump a:hover{background:var(--soft)}
@media(max-width:960px){.scards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.scards{grid-template-columns:minmax(0,1fr)}}
body{overflow-wrap:break-word}.crumb a,footer li a{display:inline-block;min-height:24px;line-height:24px}
.x{transition:background-color .2s,color .2s}.x:hover{background:var(--soft);color:var(--ink)}
.glance{padding:0;overflow:hidden}.glance>img{display:block;width:100%;height:auto;aspect-ratio:8/5;object-fit:cover}
.glance .gb{padding:18px 24px 20px}.cap{font-size:13px;color:var(--mute);padding:6px 24px 0;margin:0}
.svc>img{display:block;width:calc(100% + 48px);margin:-24px -24px 16px;aspect-ratio:8/5;object-fit:cover;border-radius:10px 10px 0 0;height:auto}
.hero figure{margin:0}.hero figcaption{font-size:13px;color:var(--mute);margin-top:6px}.scene{box-shadow:0 1px 3px #0000001a}
.calc table input,.calc table select{margin:0;min-height:42px}
.calc td{padding:8px 6px}.calc th{width:auto}
@media(max-width:680px){.calc table.stack{border:0;background:transparent}.calc table.stack thead{position:absolute;left:-9999px}.calc table.stack tbody{display:block}.calc table.stack tr{display:grid;grid-template-columns:72px minmax(0,1fr) 78px 44px;gap:8px;padding:10px 0;border-bottom:1px solid var(--line);align-items:center}.calc table.stack td{padding:0;border:0}.calc table.stack td:first-child{grid-column:1/-1}}
@media(max-width:860px){.ab{grid-template-columns:minmax(0,1fr)}}
.res{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:18px 0}
.res div{background:var(--gl);border-radius:8px;padding:14px 16px}.res b{display:block;font:700 clamp(22px,3vw,30px) Archivo,sans-serif;line-height:1.15;color:light-dark(var(--g),#9bd59b)}
.res span{font-size:14px;color:var(--mute)}
.ctl{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}.ctl button{min-height:44px}
.set{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;max-width:520px}
.x{background:none;border:1px solid var(--line);border-radius:6px;color:var(--mute);min-height:42px;min-width:42px;cursor:pointer;font-size:18px}
@media(max-width:600px){.res{grid-template-columns:minmax(0,1fr)}}
.svc ul a{color:inherit;text-decoration:none;border-bottom:1px solid var(--line)}.svc ul a:hover{color:light-dark(var(--g),#9bd59b);border-color:currentColor}
.svc ul{columns:2;column-gap:28px}.svc li{break-inside:avoid}@media(max-width:600px){.svc ul{columns:1}}
footer .copy{display:block}
footer .sv{columns:2;column-gap:24px}footer .sv li{break-inside:avoid}
.phero{background:var(--hero);color:var(--ink);border-bottom:1px solid var(--line);padding:clamp(28px,4vw,56px) max(5vw,16px)}
.phero .wrap{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(24px,4vw,48px);align-items:center}
.phero h1{color:var(--ink);font-size:clamp(28px,3.6vw,42px)}.phero p{color:var(--mute);font-size:17px;max-width:62ch}
.phero .btn-line{color:var(--acc)}.phero .cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.crumb{font-size:14px;color:var(--mute);margin:0 0 14px}.crumb a{color:var(--acc)}
.glance{background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:0;overflow:hidden}
.glance b{display:block;font:700 15px Archivo,sans-serif;margin-bottom:10px;color:var(--acc)}
.glance ul{list-style:none;margin:0;padding:0}.glance li{display:flex;gap:10px;padding:7px 0;border-top:1px solid var(--line);font-size:15px}
.glance li:first-child{border-top:0}.glance svg{color:var(--acc2);margin-top:2px}
@media(max-width:860px){.phero .wrap{grid-template-columns:minmax(0,1fr)}}
.sv-main{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:clamp(28px,4vw,56px);align-items:start}
.sv-main article h2{font-size:clamp(22px,2.4vw,28px);margin-top:1.6em}.sv-main article h2:first-child{margin-top:0}
.sv-main article ul{padding-left:20px}.sv-main article li{margin:5px 0}
.sv-main article a{color:light-dark(var(--g),#9bd59b)}
table.spec th{width:38%}
.areas{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.areas li{background:var(--soft);border:1px solid var(--line);border-radius:8px;padding:14px 16px;font-size:15px;color:var(--mute)}
.areas b{display:block;color:var(--ink);font-size:16px}
aside .card{border:1px solid var(--line);border-radius:10px;padding:22px;background:var(--card);margin-bottom:20px}
aside .card .btn{width:100%;margin-top:10px}aside .card .btn-line{color:light-dark(#173d1e,#9bd59b)}
aside h3{font-size:17px}aside ul{list-style:none;padding:0;margin:0}aside li a{display:block;padding:7px 0;border-top:1px solid var(--line);text-decoration:none;font-size:15px}
aside li a:hover{color:light-dark(var(--g),#9bd59b)}aside li a[aria-current]{font-weight:600;color:light-dark(var(--g),#9bd59b)}
@media(min-width:961px){aside{position:sticky;top:96px}}
@media(max-width:960px){.sv-main{grid-template-columns:minmax(0,1fr)}}
@media(max-width:520px){.areas{grid-template-columns:minmax(0,1fr)}}
"""
SPRITE = cut('<svg width="0"', "</svg>")
SCENE = cut('<svg class="scene"', "</svg>")
TOPHEAD = cut('<header>', "</div></header>")
CONTACT = cut('<section class="band ct" id="contact">', "</section>")
FOOTER = cut("<footer>", "</footer>")
MBAR = cut('<div class="mbar">', "</div>")
STEPS = cut('<ol class="steps">', "</ol>")

OPTS = [s["name"] for s in S] + ["Power factor correction (APFC)", "Product supply", "Company profile / vendor registration documents", "Other"]
SELECT = '<option value="">Select a service</option>' + "".join(f"<option>{esc(o)}</option>" for o in OPTS)
CONTACT = CONTACT.replace('<select id="s"></select>', f'<select id="s">{SELECT}</select>')
CONTACT = CONTACT.replace('You can attach it on WhatsApp after sending.</p>', f'You can attach it on WhatsApp after sending.<br>We use your details only to reply to your enquiry – see our <a href="privacy-policy{EXT}">privacy policy</a>.</p>')
EXTRA = ('<div class="row"><label>Approx. load (kVA)<input id="k" inputmode="decimal" placeholder="If known"></label>'
 '<label>Needed by<select id="t"><option value="">Select</option><option>Immediately</option><option>Within 1 month</option><option>1–3 months</option><option>Just planning</option></select></label></div>'
 '<label>How did you hear about us?<select id="h"><option value="">Select</option><option>Google search</option><option>Google Maps</option><option>IndiaMART / Justdial</option><option>Referral</option><option>Existing client</option><option>ChatGPT / AI assistant</option><option>Other</option></select></label>')
CONTACT = CONTACT.replace('<label>Requirement<textarea', EXTRA + '<label>Requirement<textarea')
COMPANY = [("About us","profile"),("Our clients","clients"),("Statutory details","statuary"),("Tools & plant","tools"),("Products we supply","product"),("Guides","blog"),("Free calculators","calculators"),("Careers","careers"),("Privacy policy","privacy-policy")]
LOCATIONS = [("Mumbai","electrical-contractor-in-mumbai"),("Thane & Bhiwandi","electrical-contractor-in-thane"),("Raigad & Panvel","electrical-contractor-in-raigad"),("All Maharashtra","electrical-contractor-in-maharashtra")]
footer_sv = "".join(f'<li><a href="{u(s["slug"])}">{esc(s["name"])}</a></li>' + (f'<li><a href="rent-boom-lift{EXT}">Rent a Boom Lift</a></li>' if s["slug"] == "truck-mounted-boom-lift-rental-service-for-industrial" else "") for s in S)
FOOTER = FOOTER.replace('<ul id="fsv"></ul>', f'<ul class="sv">{footer_sv}</ul>').replace('<div><h3>Services</h3>', f'<div><h3><a href="services{EXT}" style="color:#fff">Services</a></h3>')
FOOTER = FOOTER.replace('src="emblem-live.svg"', 'src="img/emblem-live.svg"')
FOOTER = FOOTER.replace('<div><h3>Contact</h3>', '<div><h3>Company</h3><ul>' + "".join(f'<li><a href="{x}{EXT}">{esc(t)}</a></li>' for t, x in COMPANY) + '</ul><h3 style="margin-top:20px">Service Locations</h3><ul>' + "".join(f'<li><a href="{x}{EXT}">{esc(t)}</a></li>' for t, x in LOCATIONS) + '</ul></div><div><h3>Contact</h3>', 1)
TOPHEAD = TOPHEAD.replace('src="logo.png"', 'src="img/logo-header.png"').replace('<a href="#clients">Clients</a>', '<a href="#clients">Clients</a><a href="load-calculator{x}">Load calculator</a>'.replace('{x}', EXT))
FOOTER = FOOTER.replace('<li><a href="#contact">Careers – send your CV</a></li>', '')

BIZ = {"@type": "Electrician", "@id": SITE + "#business", "name": "Safeline Electricals", "url": SITE,
       "logo": SITE + "img/logo-header.png", "image": SITE + "img/logo-header.png",
       "telephone": "+91-9372156520", "email": "safelineelectricals@gmail.com", "foundingDate": "1997-02",
       "founder": {"@type": "Person", "name": "Harish Madavi"},
       "address": {"@type": "PostalAddress", "streetAddress": "Plot No. ISP-10, Above Hotel Jaimatadi, Opp. Aditya Birla Company, MIDC Taloja Industrial Area",
                   "addressLocality": "Navi Mumbai", "addressRegion": "Maharashtra", "postalCode": "410208", "addressCountry": "IN"},
       "geo": {"@type": "GeoCoordinates", "latitude": 19.0558691, "longitude": 73.1055177},
       "areaServed": ["Navi Mumbai", "Thane", "Raigad", "Mumbai"]}

SCRIPT = """<script>
{
const $=id=>document.getElementById(id);
const WA='919372156520',DEPLOY=%s;
for(const a of document.querySelectorAll('a.wa'))a.href=`https://wa.me/${WA}?text=${encodeURIComponent(a.dataset.wa||'Hello Safeline Electricals, I would like a quotation for: ')}`;
document.addEventListener('click',ev=>{
 const t=ev.target.closest('[data-svc]');
 if(t&&$('s')){
  if(t.dataset.svc)$('s').value=t.dataset.svc;
  if(t.tagName==='BUTTON'){ev.preventDefault();$('contact').scrollIntoView();}
  setTimeout(()=>$('n').focus({preventScroll:true}),400);
 }
});
const ADSLEAD=%s;
const track=(e,p)=>{try{(window.dataLayer=window.dataLayer||[]).push(Object.assign({event:e},p||{}));
 if(ADSLEAD&&window.gtag&&['generate_lead','contact_call','contact_whatsapp'].includes(e))gtag('event','conversion',{send_to:ADSLEAD});}catch(x){}};window.sfTrack=track;
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;const h=a.getAttribute('href')||'';
 if(h.startsWith('tel:'))track('contact_call');else if(h.includes('wa.me'))track('contact_whatsapp');else if(h.startsWith('mailto:'))track('contact_email');});
const ddb=$('ddb'),ddp=$('ddp');
if(ddb){const setDD=o=>{ddb.setAttribute('aria-expanded',o);ddp.hidden=!o};
 ddb.addEventListener('click',()=>setDD(ddp.hidden));
 document.addEventListener('click',e=>{if(!e.target.closest('.dd'))setDD(false)});
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!ddp.hidden){setDD(false);ddb.focus()}});
 ddp.addEventListener('focusout',e=>{if(!e.relatedTarget||!e.relatedTarget.closest('.dd'))setDD(false)});}
const nav=$('nav'),menu=$('menu');
menu.addEventListener('click',()=>{const o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o)});
nav.addEventListener('click',e=>{if(e.target.tagName==='A'){nav.classList.remove('open');menu.setAttribute('aria-expanded',false)}});
const T0=Date.now();
var tsW=null;
function tsKey(){const b=$('ts-box');return b?b.dataset.sitekey||'':''}
function tsInit(){if(tsW!==null||!tsKey())return;tsW=false;
 window.__tsReady=function(){try{tsW=turnstile.render('#ts-box',{sitekey:tsKey(),appearance:'interaction-only'})}catch(e){}};
 const s=document.createElement('script');s.src='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=__tsReady';s.async=true;s.defer=true;document.head.appendChild(s)}
function tsToken(){return new Promise(r=>{if(!tsKey())return r('');tsInit();let n=0;const i=setInterval(()=>{let t='';try{t=(tsW&&window.turnstile)?(turnstile.getResponse(tsW)||''):''}catch(e){}if(t||++n>30){clearInterval(i);r(t)}},100)})}
if($('f')&&tsKey()){$('f').addEventListener('focusin',tsInit,{once:true})}
if($('f')){$('f').addEventListener('submit',ev=>{
 ev.preventDefault();
 const v=k=>$(k).value.trim();
 const chk=[['n',!v('n'),'Please enter your name.'],['p',v('p').replace(/\\D/g,'').length<10,'Please enter a 10-digit phone number.'],['s',!v('s'),'Please select a service.']];
 let first=null;
 for(const [id,bad,msg] of chk){const el=$(id);el.removeAttribute('aria-invalid');const old=$(id+'-e');if(old)old.remove();
  if(bad){el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',id+'-e');el.insertAdjacentHTML('afterend',`<span class="ferr" id="${id}-e">${msg}</span>`);first=first||el;}}
 if(first){$('err').textContent='Please correct the highlighted fields.';first.focus();return;}
 $('err').textContent='';
 const btn=$('f').querySelector('button[type=submit]');btn.disabled=true;const bt=btn.textContent;btn.textContent='Sending…';
 const d={name:v('n'),company:v('c'),phone:v('p'),email:v('e'),service:v('s'),site:v('l'),message:v('m'),load:v('k'),timeline:v('t'),source:v('h'),page:location.pathname,website:$('hp')?$('hp').value:'',ts:String(Date.now()-T0)};
 const sent=DEPLOY?tsToken().then(tk=>fetch('send.php',{method:'POST',body:new URLSearchParams(Object.assign({},d,{'cf-turnstile-response':tk}))})).then(r=>r.ok?r.json():{ok:false}).catch(()=>({ok:false})):Promise.resolve({ok:true});
 const msg=['Hello Safeline Electricals, new enquiry:','Name: '+d.name,d.company&&'Company: '+d.company,'Phone: '+d.phone,d.email&&'Email: '+d.email,'Service: '+d.service,d.site&&'Site: '+d.site,d.load&&'Load: '+d.load+' kVA',d.timeline&&'Needed by: '+d.timeline,d.message&&'Requirement: '+d.message].filter(Boolean).join('\\n');
 $('send').href=`https://wa.me/${WA}?text=${encodeURIComponent(msg)}`;
 sent.then(res=>{btn.disabled=false;btn.textContent=bt;track('generate_lead',{service:d.service});const h=$('done').querySelector('h3'),pp=$('done').querySelector('p');
  if(!(res&&res.ok)){h.textContent='We could not email your enquiry';pp.textContent='Please send it to us on WhatsApp below (your details are filled in), or call us directly.';}$('fields').style.display='none';$('done').classList.add('show');$('done').querySelector('h3').setAttribute('tabindex','-1');$('done').querySelector('h3').focus();});
});
$('edit').addEventListener('click',()=>{$('fields').style.display='';$('done').classList.remove('show')});}
$('yr').textContent=new Date().getFullYear();
}
</script>""" % ("true" if MODE == "deploy" else "false", json.dumps(PG.ADS_CONVERSION if (MODE == "deploy" and PG.ADS_CONVERSION_MODE == "leads") else ""))
HONEYPOT = '<input id="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">'
TURNSTILE = f'<div id="ts-box" data-sitekey="{html.escape(PG.TURNSTILE_SITE_KEY)}"></div>' if (PG.TURNSTILE_SITE_KEY and MODE == "deploy") else '<div id="ts-box" data-sitekey=""></div>'
CONTACT = CONTACT.replace('<div id="fields">', '<div id="fields">' + HONEYPOT)
CONTACT = CONTACT.replace('<button class="btn btn-red" type="submit"', TURNSTILE + '<button class="btn btn-red" type="submit"', 1)
if MODE == "deploy":
    CONTACT = CONTACT.replace("Thank you – your enquiry is ready.", "Thank you – we've received your enquiry.").replace(
        "Send it to us on WhatsApp to get the fastest response, or call us directly.",
        "Our engineer will call you back. For a faster response, also send it on WhatsApp or call us.")

GSC = f'\n<meta name="google-site-verification" content="{PG.GSC_VERIFY}">' if PG.GSC_VERIFY else ""
GTM = (f"\n<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{PG.GTM_ID}');</script>"
       if PG.GTM_ID and MODE == "deploy" else "")
ADS = ""
if PG.ADS_ID and MODE == "deploy":
    ADS = (f'\n<script async src="https://www.googletagmanager.com/gtag/js?id={PG.ADS_ID}"></script>'
           f"\n<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{PG.ADS_ID}');"
           + (f"gtag('event','conversion',{{'send_to':'{PG.ADS_CONVERSION}','transaction_id':''}});" if PG.ADS_CONVERSION_MODE == "pageview" else "")
           + "</script>")
def head(title, meta, canon, ld):
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="Safeline Electricals">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}img/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">{GSC}{ADS}{GTM}
<meta name="geo.region" content="IN-MH"><meta name="geo.placename" content="Navi Mumbai">
<link rel="icon" href="img/emblem.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld}, ensure_ascii=False)}</script>
<style>{STYLE}</style>
</head>
<body>
{SPRITE}
"""

# The Rent a Boom Lift landing page (boomlift.py) is listed among the services, right after
# the Boom Lift Rental service page, in the Services menu, the footer and the services page.
LIFT_AFTER = "truck-mounted-boom-lift-rental-service-for-industrial"
LIFT_NAME = "Rent a Boom Lift – Instant Price"
LIFT_INTRO = "Boom lift, hydraulic ladder or sky lift on rent with operator. Pick the work, height, area and days to see your price in under a minute."
def lift_li(x): return f'<li><a href="rent-boom-lift{EXT}">{esc(LIFT_NAME)}</a></li>' if x["slug"] == LIFT_AFTER else ""
def services_menu():
    cols = "".join(
        f'<div><p class="ddh">{esc(g)}</p><ul>' + "".join(f'<li><a href="{u(x["slug"])}">{esc(x["name"])}</a></li>' + lift_li(x) for x in S if x["group"] == g) + "</ul></div>"
        for g in GROUPS)
    return (f'<div class="dd"><button type="button" class="ddb" id="ddb" aria-expanded="false" aria-controls="ddp">Services'
            f'<svg class="chev" viewBox="0 0 24 24" width="16" height="16"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2"/></svg></button>'
            f'<div class="ddp" id="ddp" hidden><div class="ddg">{cols}</div><a class="ddall" href="services{EXT}">View all services →</a></div></div>')

NAV_RE = re.compile(r'<nav id="nav">.*?</nav>', re.S)
def tophead(home):
    t = NAV_RE.sub(lambda m: '<nav id="nav">' + services_menu() + f'<a href="product{EXT}">Products</a><a href="profile{EXT}">About</a><a href="clients{EXT}">Clients</a><a href="blog{EXT}">Guides</a><a href="calculators{EXT}">Calculators</a><a href="contact{EXT}">Contact</a><a href="careers{EXT}">Careers</a></nav>', TOPHEAD)
    if not home:
        t = t.replace('href="#top"', f'href="{HOME}"')
        for a in ["process", "clients", "about"]:
            t = t.replace(f'href="#{a}"', f'href="{HOME}#{a}"')
    return t

def faq_html(faq):
    return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
CHECK = '<svg class="i"><use href="#i-check"/></svg>'
AREAS = """<ul class="areas">
<li><b>Navi Mumbai</b>Taloja MIDC, Turbhe, Vashi, Kalamboli, Dronagiri</li>
<li><b>Raigad</b>Panvel, Patalganga, Khopoli, Roha, Mahad, Alibaug</li>
<li><b>Thane</b>Wagle Estate, Bhiwandi, Dombivli, Ambarnath</li>
<li><b>Mumbai</b>Andheri MIDC, Wadala, Chembur &amp; Greater Mumbai</li></ul>
<p class="meta" style="margin-top:12px"><b>Across Maharashtra (large &amp; turnkey projects):</b> Pune, Nashik, Chhatrapati Sambhajinagar, Nagpur, Kolhapur and other MIDC hubs — plus outstation projects depending on scope (<a href="electrical-contractor-in-maharashtra.php" style="color:var(--acc)">details</a>).</p>"""

CLIENT_LOGOS = [
    ("1.webp", "Hikal"), ("2.webp", "IDBI Bank"), ("3.webp", "Indian Institute of Geomagnetism"), ("4.webp", "MJ Biopharm Pvt. Ltd."),
    ("5.webp", "MIDC"), ("6.webp", "United Van Der Horst Ltd."), ("7.webp", "Asian Paints"), ("8.webp", "Shirke"),
    ("9.webp", "Bhushan Steel"), ("10.webp", "Central Warehousing Corporation"), ("11.webp", "Deepak Fertilisers and Petrochemicals"),
    ("12.webp", "Exide Industries"), ("13.webp", "Indian Oil Corporation Ltd."), ("23.jpg", "Mahanagar Gas Ltd. (MGL)"), ("14.webp", "Infocity"),
    ("15.webp", "Kala Jyothi"), ("16.webp", "Lubrizol India"), ("17.webp", "Maharashtra State Warehousing Corporation"),
    ("18.webp", "Namco Industries"), ("19.webp", "Powerika"), ("20.webp", "Rohm and Haas India"),
    ("21.webp", "Steel Authority of India Ltd."), ("22.webp", "Tatsuno India"),
]

def client_logos_html():
    return '<ul class="cl-logos">' + "".join(
        f'<li><img src="img/clients/{f}" alt="{esc(n)} - Safeline Electricals client" width="160" height="98" loading="lazy" decoding="async"></li>'
        for f, n in CLIENT_LOGOS
    ) + '</ul>'

def tool_card(slug):
    t = CL.TOOL_CARDS.get(slug)
    if not t: return ""
    return (f'<div class="card"><p class="meta" style="margin:0 0 4px">Free tool</p><h3>{esc(t[1])}</h3>'
            f'<p style="color:var(--mute);font-size:15px;margin:0">{esc(t[2])}</p>'
            f'<a class="btn btn-line" href="{t[0]}{EXT}">Open the calculator</a></div>')
LIFT_CTA = (f'<p class="liftcta"><a href="rent-boom-lift{EXT}"><b>Get an instant boom lift price</b>'
            f'<span>Pick the work, height, area and days – see your rent in under a minute →</span></a></p>')
def service_page(s):
    canon = SITE + s["slug"] + ".php"
    others = "".join(f'<li><a href="{u(o["slug"])}"{" aria-current=page" if o is s else ""}>{esc(o["name"])}</a></li>' for o in S)
    secs = "".join(f"<h2>{esc(h)}</h2>{fill(b)}" for h, b in s["sections"])
    ld = [BIZ,
          {"@type": "Service", "name": s["h1"], "serviceType": s["name"], "description": s["meta"], "provider": {"@id": SITE + "#business"},
           "areaServed": ["Mumbai", "Navi Mumbai", "Thane", "Raigad", "Maharashtra"], "url": canon},
          {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
              {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "services.php"},
              {"@type": "ListItem", "position": 3, "name": s["name"], "item": canon}]},
          faq_ld(s["faq"])]
    name = esc(s["name"])
    return head(s["title"], s["meta"], canon, ld) + tophead(False) + f"""
<main id="top">
<section class="phero"><div class="wrap">
 <div>
  <p class="crumb"><a href="{HOME}">Home</a> › <a href="services{EXT}">Services</a> › {name}</p>
  <h1>{esc(s["h1"])}</h1>
  <p>{esc(s["intro"])}</p>
  <div class="cta">
   <a class="btn btn-red" href="#contact" data-svc="{name}"><svg class="i"><use href="#i-quote"/></svg>Request a quote</a>
   <a class="btn btn-line wa" data-wa="Hello Safeline Electricals, I need a quotation for {name}. Site location: " href="https://wa.me/919372156520" target="_blank" rel="noopener"><svg class="i"><use href="#i-wa"/></svg>WhatsApp us</a>
  </div>{LIFT_CTA if s["slug"] == "truck-mounted-boom-lift-rental-service-for-industrial" else ""}
 </div>
 <div class="glance"><img src="img/photos/{PHOTO[s["slug"]] if "." in PHOTO[s["slug"]] else PHOTO[s["slug"]] + ".webp"}" alt="{esc(PHOTO_CAP[PHOTO[s["slug"]]])}" width="400" height="250" fetchpriority="high"><p class="cap">{esc(PHOTO_CAP[PHOTO[s["slug"]]])}</p><div class="gb"><b>At a glance</b><ul>{"".join(f"<li>{CHECK}<span>{esc(g)}</span></li>" for g in s["glance"])}</ul></div></div>
</div></section>

<section class="band"><div class="wrap sv-main">
 <article>
  {secs}
  <h2>Areas we serve – {LOC}</h2>
  <p>We work from our office in MIDC Taloja, Navi Mumbai, and take up this work across:</p>
  {AREAS}
  <h2>Why Safeline Electricals</h2>
  <ul>
   <li>A-Class Government licensed electrical contractor (Licence MC-11434), PWD Class “A” registered</li>
   <li>Established in 1997, with over 25 years of electrical, mechanical and civil work</li>
   <li>Projects for central and state government bodies, PSUs and private industry – including Indian Oil, MIDC and SAIL</li>
  </ul>
  <h2>Frequently asked questions</h2>
  {faq_html(s["faq"])}
 </article>
 <aside>
  <div class="card">
   <h3>Get a quote for {name}</h3>
   <p style="color:var(--mute);font-size:15px;margin:0">Share your scope or BOQ and site location.</p>
   <a class="btn btn-red" href="#contact" data-svc="{name}">Request a quote</a>
   <a class="btn btn-line" href="tel:+919372156520">Call +91 93721 56520</a>
  </div>
  {tool_card(s["slug"])}
  <div class="card"><h3>Our services</h3><ul>{others}</ul></div>
 </aside>
</div></section>

<section class="band" style="background:var(--soft)"><div class="wrap">
 <h2>How a project runs</h2>
 {STEPS}
</div></section>
""" + CONTACT + "\n</main>\n" + FOOTER + "\n" + MBAR + "\n" + SCRIPT + "\n</body>\n</html>\n"

def home_page():
    h = src
    body = h[h.index("<main"):h.index("</main>") + len("</main>")]
    # hero H1 keeps the "Electrical Contractor in Navi Mumbai" phrase the old homepage ranked for
    body = body.replace("<h1>HT &amp; LT electrical contracting for industry, since 1997</h1>",
                        f"<h1>{esc(PG.HOME_H1)}</h1><p class=\"sub\">A-Class licensed · HT &amp; LT works since 1997</p>")
    body = body.replace("in Taloja MIDC, Navi Mumbai.</p>", "in Taloja MIDC, Navi Mumbai, serving Navi Mumbai, Thane &amp; Raigad.</p>")
    cards = []
    icons = {"Substations & HT": "sub", "LT & building services": "panel", "Maintenance & approvals": "wrench", "Lighting & equipment": "light"}
    blurbs = {"Substations & HT": "Supply, erection, testing and commissioning up to 33 kV.",
              "LT & building services": "Panels, earthing, cable trays and DG sets for plants and buildings.",
              "Maintenance & approvals": "Keep the plant running and the approvals in place.",
              "Lighting & equipment": "Outdoor lighting for industrial areas, plus equipment on hire."}
    for g in GROUPS:
        items = "".join(f'<li><a href="{u(s["slug"])}">{esc(s["name"])}</a></li>' for s in S if s["group"] == g)
        cards.append(f'<article class="svc"><img src="img/photos/{GPHOTO[g]}.webp" alt="{esc(PHOTO_CAP[GPHOTO[g]])}" width="400" height="250" loading="lazy" decoding="async"><div class="ic"><svg><use href="#i-{icons[g]}"/></svg></div><h3>{esc(g)}</h3><p style="color:var(--mute);font-size:15px">{blurbs[g]}</p><ul>{items}</ul><button type="button" data-svc="">Request a quote →</button></article>')
    body = body.replace('<div class="sgrid" id="sgrid"></div>', '<div class="sgrid">' + "".join(cards) + f'</div><p style="margin-top:24px"><a class="btn btn-line" style="color:var(--acc)" href="services{EXT}">View all services</a></p>')
    body = body.replace('data-svc="MSEDCL / PWD liaisoning &amp; load sanction">Discuss your load requirement</a>',
                        f'data-svc="Liaisoning – MSEDCL &amp; PWD">Discuss your load requirement</a> <a class="btn btn-line" style="color:light-dark(#173d1e,#9bd59b)" href="{u("liasoning-work-MSEDCL-PWD-navi-mumbai")}">How liaisoning works</a>').replace('<li>Required load in KW / KVA</li>', f'<li>Required load in KW / KVA – <a href="load-calculator{EXT}">estimate it here</a></li>')
    G = ['Indian Oil Corporation Ltd. <small>– Taloja, Vashi, Turbhe, Wadala</small>','Mahanagar Gas Ltd. (MGL)','MIDC <small>– Ambarnath &amp; Alibaug divisions</small>','Steel Authority of India Ltd. <small>– Kalamboli</small>','Central Warehousing Corporation <small>– Dronagiri, Kalamboli</small>','Maharashtra State Warehousing Corporation <small>– Taloja</small>','Indian Institute of Geomagnetism <small>– Navi Mumbai, Alibaug</small>','Police Headquarters, Kalamboli']
    P = ['Asian Paints','Exide Industries','Deepak Fertilizers &amp; Petrochemicals','Lubrizol India','Hikal','Rohm and Haas India','Bombay Breweries','Tatsuno India','Namco Industries <small>– Khopoli</small>','Omiya India','Technova Imaging Systems','Bhushan Steel','Powerika','M J Biopharmaceuticals']
    body = body.replace('<ul class="chips" id="gov"></ul>', '<ul class="chips">' + "".join(f"<li>{x}</li>" for x in G) + "</ul>")
    body = body.replace('<ul class="chips" id="pvt"></ul>', '<ul class="chips">' + "".join(f"<li>{x}</li>" for x in P) + "</ul>")
    F = [('Which areas do you serve?', 'We work mainly in Navi Mumbai, Thane, Raigad and Mumbai. Projects in other states are taken up depending on scope.'),
         ('Are you a licensed electrical contractor?', 'Yes. We hold Government electrical contractor licence MC-11434 (A-Class) and PWD Class “A” registration.'),
         ('Can you get MSEDCL load sanction for our plant?', 'Yes. We handle MSEDCL and PWD liaisoning for new connections and load enhancement up to 5000 KVA.'),
         ('Do you offer annual maintenance contracts?', 'Yes. Our electrical AMC covers preventive and breakdown maintenance, including 22 kV indoor and outdoor substations.'),
         ('Can you share documents for vendor registration?', 'Yes. Request our company profile through the form and we will send the licence, registration and statutory details.')]
    body = body.replace('<div id="faq"></div>', '<div>' + faq_html(F) + '</div>')
    body = body.replace('Request company profile</a>', f'Request company profile</a> <a class="btn btn-line" style="color:var(--acc)" href="profile{EXT}">More about us</a>', 1)
    logos = client_logos_html()
    body = re.sub(r'(<section class="band" id="clients".*?</div>\s*</div>)', lambda m: m.group(1) + logos + f'<p style="margin-top:22px"><a class="btn btn-line" style="color:var(--acc)" href="clients{EXT}">See all clients</a></p>', body, count=1, flags=re.S)
    if MODE == "deploy":
        # Scheduled backlog plus the three newest already live; PHP shows the first three
        # whose time has come, so the band rotates on its own with no rebuild.
        latest = "<?php $sl_n = 0; ?>" + "".join(
            "<?php if ($sl_n < 3 && time() >= %d) { $sl_n++; ?>%s<?php } ?>" % (pub_ts(g), guide_card(g))
            for g in FUTURE_GUIDES + PUB_GUIDES[:3])
    else:
        latest = "".join(guide_card(g) for g in PUB_GUIDES[:3])
    guides_band = f'<section class="band" style="border-top:1px solid var(--line)" id="guides"><div class="wrap"><h2>Latest from our guides</h2><p class="lead">Practical guides for plant owners and engineers in Maharashtra.</p><div class="scards">{latest}</div><p style="margin-top:24px"><a class="btn btn-line" style="color:var(--acc)" href="blog{EXT}">View all guides →</a></p></div></section>\n'
    body = body.replace(cut('<section class="band ct" id="contact">', "</section>", body), guides_band + CONTACT)
    body = body.replace('data-svc="Company profile / vendor registration documents"', 'data-svc="Company profile / vendor registration documents"')
    slides = [
        ("stock/transformer-yard.webp", "High-voltage transformer at an outdoor substation"),
        ("stock/substation-yard.webp", "22 kV / 33 kV outdoor substation yard"),
        ("stock/switchgear.webp", "Industrial LT & HT switchgear panels"),
        ("stock/engineers-drawings.webp", "Engineers reviewing substation drawings & approvals"),
        ("stock/site-survey.webp", "Site survey and load inspection"),
        ("stock/engineering-team.webp", "Safeline engineering & execution team"),
        ("stock/hv-switchgear-yard.jpg", "High-voltage switchgear installation"),
        ("stock/outdoor-transformer-unit.jpg", "Outdoor distribution transformer unit"),
        ("stock/electrical-switchgear-bay.jpg", "Electrical switchgear bay"),
        ("stock/high-mast-lamp.jpg", "Industrial high-mast lighting installation"),
        ("hero-substation.webp", "Substation erection, testing and commissioning"),
    ]
    imgs = "".join(
        '<img src="img/photos/' + f + '" alt="' + esc(c) + '" width="800" height="500" class="' + ("on" if i==0 else "") + '" ' + ('fetchpriority="high"' if i==0 else 'loading="lazy" decoding="async"') + '>'
        for i, (f, c) in enumerate(slides)
    )
    dots = "".join(f'<button type="button" aria-label="Show photo {i+1}" class="{"on" if i==0 else ""}"></button>' for i in range(len(slides)))
    hero_slide = (
        f'<figure class="hslide" id="hslide"><div class="hs-track">{imgs}'
        f'<button type="button" class="hs-nav hs-prev" aria-label="Previous photo">‹</button>'
        f'<button type="button" class="hs-nav hs-next" aria-label="Next photo">›</button></div>'
        f'<figcaption class="hs-bar"><span id="hs-cap">{esc(slides[0][1])}</span><span class="hs-dots">{dots}</span></figcaption></figure>'
        f'<script>(function(){{const r=document.getElementById("hslide");if(!r)return;const im=r.querySelectorAll("img"),dt=r.querySelectorAll(".hs-dots button"),cap=document.getElementById("hs-cap");let i=0,t;function go(n){{im[i].classList.remove("on");dt[i].classList.remove("on");i=(n+im.length)%im.length;im[i].classList.add("on");dt[i].classList.add("on");cap.textContent=im[i].alt}}function start(){{if(matchMedia("(prefers-reduced-motion:reduce)").matches)return;clearInterval(t);t=setInterval(()=>go(i+1),2000)}}r.querySelector(".hs-prev").onclick=()=>{{go(i-1);start()}};r.querySelector(".hs-next").onclick=()=>{{go(i+1);start()}};dt.forEach((b,k)=>b.onclick=()=>{{go(k);start()}});r.onmouseenter=()=>clearInterval(t);r.onmouseleave=start;start()}})()</script>'
    )
    body = body.replace(SCENE, hero_slide)
    canon = SITE
    title = PG.HOME_TITLE
    meta = PG.HOME_META
    return head(title, meta, canon, [BIZ, faq_ld(F)]) + tophead(True) + body + "\n" + FOOTER + "\n" + MBAR + "\n" + SCRIPT + "\n</body>\n</html>\n"

def simple_page(slug, title, meta, h1, intro, body, extra_js="", contact=True, crumb="", ld_extra=None, noindex=False, mid=None):
    canon = SITE + slug + ".php"
    items = [{"@type":"ListItem","position":1,"name":"Home","item":SITE}]
    if mid: items.append({"@type":"ListItem","position":2,"name":mid[0],"item":SITE + mid[1] + ".php"})
    items.append({"@type":"ListItem","position":len(items)+1,"name":crumb or h1,"item":canon})
    ld = [BIZ, {"@type":"BreadcrumbList","itemListElement":items}] + (ld_extra or [])
    hero = "" if slug == "product" else f"""<section class="phero"><div class="wrap" style="grid-template-columns:minmax(0,1fr)">
 <div><p class="crumb"><a href="{HOME}">Home</a> › {(f'<a href="{mid[1]}{EXT}">{esc(mid[0])}</a> › ') if mid else ''}{esc(crumb or h1)}</p><h1>{esc(h1)}</h1><p>{esc(intro)}</p></div>
</div></section>
"""
    page = head(title, meta, canon, ld) + tophead(False) + f"""
<main id="top">
{hero}{body}
""" + (CONTACT if contact else "") + "\n</main>\n" + FOOTER + "\n" + MBAR + "\n" + SCRIPT + extra_js + "\n</body>\n</html>\n"
    if noindex: page = page.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex, follow">')
    return page if contact else page.replace('href="#contact"', f'href="{HOME}#contact"')

CALC_BODY = """<section class="band calc"><div class="wrap">
 <h2>1. List your electrical loads</h2>
 <p class="lead">Add each machine or group of equipment with its rating. Use the quick-add buttons, then edit the numbers.</p>
 <div class="ctl" id="pre"></div>
 <div class="scroll"><table class="stack" id="tbl"><thead><tr><th>Equipment</th><th>Qty</th><th>Rating</th><th>Unit</th><th></th></tr></thead><tbody id="rows"></tbody></table></div>
 <p id="empty" role="status" hidden style="color:var(--mute)">No loads added yet. Use the buttons above to add your equipment.</p>
 <div class="ctl"><button class="btn btn-line" type="button" id="add" style="color:light-dark(#173d1e,#9bd59b)">+ Add a row</button></div>
 <h2 style="margin-top:1.4em">2. Assumptions</h2>
 <div class="set">
  <label>Demand factor (%)<input id="df" type="number" min="10" max="100" value="80" inputmode="numeric"></label>
  <label>Power factor<input id="pf" type="number" min="0.5" max="1" step="0.01" value="0.9" inputmode="decimal"></label>
 </div>
 <p style="color:var(--mute);font-size:15px">Demand factor is the share of connected load running at the same time. 70–80% is a common starting point for industrial units.</p>
 <h2 style="margin-top:1.4em">3. Your estimate</h2>
 <div class="res" aria-live="polite">
  <div><b id="o1">0 kW</b><span>Connected load</span></div>
  <div><b id="o2">0 kVA</b><span>Estimated maximum demand</span></div>
  <div><b id="o3">–</b><span>Suggested transformer (with 20% margin)</span></div>
 </div>
 <p style="color:var(--mute);font-size:14px">This is a rough planning estimate. The sanctioned load, supply voltage (HT or LT) and transformer rating are confirmed by our engineer after a site survey and as per MSEDCL requirements.</p>
 <button class="btn btn-red" type="button" id="sendest">Send this estimate to our engineer</button>
 <h2 style="margin-top:1.6em">Documents to keep ready for a new connection or load enhancement</h2>
 <ul><li>Site address and existing connection details, if any</li><li>Required load in KW / KVA (your estimate above)</li><li>Single-line diagram or electrical drawing, if available</li><li>The date by which you need supply</li></ul>
 <p>See how we handle <a href="{u_msedcl}">MSEDCL load sanction</a> and <a href="{u_insp}">electrical inspector approval</a>.</p>
</div></section>"""
CALC_JS = """<script>
{
const $=id=>document.getElementById(id);
const P=[['Motor',1,7.5,'kW'],['Motor (HP)',1,10,'HP'],['Lighting',1,5,'kW'],['AC unit',1,2,'kW'],['Heater / oven',1,15,'kW'],['Compressor',1,22,'kW']];
const T=[63,100,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500];
const rows=$('rows');
const row=(n='',q=1,r='',un='kW')=>{const tr=document.createElement('tr');tr.innerHTML=`<td><input aria-label="Equipment" value="${n}"></td><td><input aria-label="Quantity" type="number" min="0" value="${q}" inputmode="numeric"></td><td><input aria-label="Rating" type="number" min="0" step="0.1" value="${r}" inputmode="decimal"></td><td><select aria-label="Unit"><option${un=='kW'?' selected':''}>kW</option><option${un=='HP'?' selected':''}>HP</option></select></td><td><button type="button" class="x" aria-label="Remove row"><span aria-hidden="true">×</span></button></td>`;rows.appendChild(tr);calc();};
$('pre').innerHTML=P.map((p,i)=>`<button type="button" class="btn btn-line" style="color:light-dark(#173d1e,#9bd59b)" data-i="${i}">+ ${p[0]}</button>`).join('');
$('pre').addEventListener('click',e=>{const b=e.target.closest('[data-i]');if(b)row(...P[b.dataset.i])});
$('add').addEventListener('click',()=>row());
rows.addEventListener('click',e=>{const x=e.target.closest('.x');if(x){const tr=x.closest('tr'),nx=tr.nextElementSibling||tr.previousElementSibling;tr.remove();calc();(nx?nx.querySelector('input'):$('add')).focus()}});
document.addEventListener('input',e=>{if(e.target.closest('.calc'))calc()});
let last={};
function calc(){let kw=0;const items=[];for(const tr of rows.rows){const [n,q,r,u]=tr.querySelectorAll('input,select');const k=(+q.value||0)*(+r.value||0)*(u.value=='HP'?0.746:1);kw+=k;if(k)items.push(`${n.value||'Load'}: ${q.value} x ${r.value} ${u.value}`)}
 const df=Math.min(100,Math.max(10,+$('df').value||80))/100,pf=Math.min(1,Math.max(0.5,+$('pf').value||0.9));const kva=kw*df/pf;const need=kva*1.2;const t=T.find(x=>x>=need);
 $('o1').textContent=kw.toFixed(1)+' kW';$('o2').textContent=Math.round(kva)+' kVA';$('o3').textContent=kva?(t?t+' kVA':'Above 2500 kVA'):'–';
 last={kw,kva,t,items,df,pf};
 [...rows.rows].forEach((tr,i)=>{const nm=tr.querySelector('input').value.trim();tr.querySelector('.x').setAttribute('aria-label','Remove '+(nm||'row '+(i+1)))});
 $('empty').hidden=rows.rows.length>0;$('tbl').hidden=rows.rows.length===0;$('sendest').disabled=!kva}
$('sendest').addEventListener('click',()=>{window.sfTrack&&sfTrack('calculator_estimate',{kva:Math.round(last.kva||0)});if($('s'))$('s').value='MSEDCL Load Sanction';$('k').value=Math.round(last.kva||0);
 $('m').value=`Load estimate: connected ${last.kw.toFixed(1)} kW, max demand ~${Math.round(last.kva)} kVA (DF ${Math.round(last.df*100)}%, PF ${last.pf}).\\n`+last.items.join('\\n');
 $('contact').scrollIntoView();setTimeout(()=>$('n').focus({preventScroll:true}),400)});
row('Motor',4,7.5,'kW');row('Lighting',1,5,'kW');
}
</script>"""
# Careers: open positions + quick apply. Applications go to the HR WhatsApp number
# (95946 67999, careers only) or by email. Styles and script are used on careers only.
CAREERS_CSS = r"""/* open positions + quick apply */
.jobs-band{padding-bottom:0}
.jobs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:24px}
.job{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:22px 24px;display:flex;flex-direction:column;transition:border-color .2s,box-shadow .2s}
.job:hover{border-color:#b9c7b9;box-shadow:0 6px 18px #0000001a}
.job .jtag{display:inline-block;align-self:flex-start;background:var(--gl);color:var(--acc2);font:600 13px Inter,sans-serif;border-radius:999px;padding:4px 10px;margin-bottom:12px}
.job h3{font-size:21px;margin-bottom:4px}
.job .jloc{color:var(--mute);font-size:15px;margin:0 0 14px}
.job .jpay{font:700 22px Archivo,sans-serif;color:var(--acc2);margin:0 0 14px}.job .jpay small{font:500 14px Inter,sans-serif;color:var(--mute)}
.job dl{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:6px 14px;margin:0 0 18px;font-size:15px}
.job dt{color:var(--mute)}.job dd{margin:0}
.job .jbtns{margin-top:auto;display:flex;flex-wrap:wrap;gap:10px}
.job .jbtns .btn-line{color:var(--acc2)}
@media(max-width:760px){.jobs{grid-template-columns:minmax(0,1fr)}}
.job h3 a{color:inherit;text-decoration:none}.job h3 a:hover{text-decoration:underline}
.jfacts{display:grid;grid-template-columns:max-content minmax(0,1fr);gap:8px 16px;margin:0 0 24px;padding:18px 20px;background:var(--card);border:1px solid var(--line);border-radius:10px}
.jfacts dt{color:var(--mute)}.jfacts dd{margin:0;font-weight:500}
.jclosed{background:var(--soft);border:1px solid var(--line);border-radius:10px;padding:14px 18px}
@media(max-width:520px){.jfacts{grid-template-columns:minmax(0,1fr);gap:2px}.jfacts dd{margin-bottom:8px}}
dialog.ja{border:0;padding:0;border-radius:12px;width:min(560px,94vw);max-height:92dvh;background:var(--card);color:var(--ink);box-shadow:0 20px 50px #0000004d}
dialog.ja::backdrop{background:#0f2a14a6}
dialog.ja form{border:0;box-shadow:none;border-radius:0;margin:0}
.ja-head{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;margin-bottom:6px}
.ja-head h2{font-size:24px;margin:0}
.ja-head p{color:var(--mute);font-size:14px;margin:4px 0 0}
.ja-x{background:none;border:1px solid var(--line);border-radius:6px;min-width:42px;min-height:42px;font-size:22px;line-height:1;color:var(--mute);cursor:pointer;flex:none}
.ja-x:hover{background:var(--soft);color:var(--ink)}
.ja-sep{border:0;border-top:1px solid var(--line);margin:4px 0 16px}
.ja-send{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px;margin-top:4px}
.ja-send .btn-line{color:var(--acc2)}
@media(max-width:520px){.ja-send{grid-template-columns:minmax(0,1fr)}}
"""
CAREERS_JS = r"""
<script>
{
const JOB_WA='919594667999',JOB_MAIL='safelineelectricals@gmail.com';
const $=id=>document.getElementById(id);
const dlg=$('ja'),f=$('ja-f');
let opener=null;
const open=role=>{
 $('ja-role').value=role;$('ja-h').textContent='Apply: '+role;$('ja-err').textContent='';
 if(dlg.showModal)dlg.showModal();else dlg.setAttribute('open','');
 $('ja-n').focus();
 if(window.sfTrack)sfTrack('job_apply_open',{role});
};
document.addEventListener('click',e=>{const b=e.target.closest('[data-apply]');if(b){opener=b;open(b.dataset.apply);}});
$('ja-role').addEventListener('change',e=>{$('ja-h').textContent='Apply: '+e.target.value});
$('ja-x').addEventListener('click',()=>dlg.close());
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close();});
dlg.addEventListener('close',()=>{if(opener)opener.focus();});
f.addEventListener('submit',ev=>{
 ev.preventDefault();
 const how=ev.submitter&&ev.submitter.value==='mail'?'mail':'wa';
 const v=k=>$(k).value.trim();
 const chk=[['ja-n',!v('ja-n'),'Please enter your name.'],['ja-p',v('ja-p').replace(/\D/g,'').length<10,'Please enter a 10-digit mobile number.'],['ja-q',!v('ja-q'),'Please select your qualification.'],['ja-x2',!v('ja-x2'),'Please select your experience.'],['ja-l',!v('ja-l'),'Please enter where you live.']];
 let first=null;
 for(const [id,bad,msg] of chk){const el=$(id);el.removeAttribute('aria-invalid');const old=$(id+'-e');if(old)old.remove();
  if(bad){el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',id+'-e');el.insertAdjacentHTML('afterend',`<span class="ferr" id="${id}-e">${msg}</span>`);first=first||el;}}
 if(first){$('ja-err').textContent='Please correct the highlighted fields.';first.focus();return;}
 $('ja-err').textContent='';
 const role=v('ja-role');
 const lines=['Hello Safeline Electricals, I want to apply for the '+role+' job.','','Name: '+v('ja-n'),'Mobile: '+v('ja-p'),'Qualification: '+v('ja-q'),'Experience: '+v('ja-x2'),'Lives in: '+v('ja-l'),v('ja-m')?'About my work: '+v('ja-m'):null].filter(x=>x!==null);
 const body=lines.join('\n');
 if(window.sfTrack)sfTrack('job_apply',{role,channel:how});
 if(how==='wa')window.open(`https://wa.me/${JOB_WA}?text=${encodeURIComponent(body)}`,'_blank','noopener');
 else location.href=`mailto:${JOB_MAIL}?subject=${encodeURIComponent('Job application: '+role+' – '+v('ja-n'))}&body=${encodeURIComponent(body+'\n\n(CV attached)')}`;
 dlg.close();
});
}
</script>"""
CAREERS_BODY = r"""<section class="band jobs-band" id="openings" aria-labelledby="openings-h"><div class="wrap">
 <h2 id="openings-h">Open positions</h2>
 <p class="lead">Apply in under a minute. Fill a short form and send it to us on WhatsApp or by email.</p>
 <p class="meta"><b style="color:var(--ink)">Minimum qualification: ITI.</b> We are hiring experienced candidates only, not freshers.</p>
 __JOB_CARDS__
</div></section>
__JOB_DIALOG__
<section class="band"><div class="wrap sv-main">
 <article>
  <figure style="margin:0 0 8px"><img src="img/photos/stock/site-team.webp" alt="Construction workers on a steel structure at sunset" width="800" height="500" style="width:100%;height:auto;border-radius:10px"><figcaption class="meta" style="font-size:13px">Construction workers on a steel structure at sunset</figcaption></figure>
  <h2>Work on industrial electrical projects</h2>
  <p>Safeline Electricals has carried out electrical, mechanical and civil work since 1997 for government bodies, PSUs and private industry across Navi Mumbai, Thane and Raigad. Our teams work on substations, HT and LT cabling, panels, earthing and maintenance at industrial sites.</p>
  <h2>Who we look for</h2>
  <ul><li><b>ITI Electricians</b> – site installation, cabling, panel and maintenance work</li><li>Other site and supervisory roles from time to time</li></ul>
  <h2>How to apply</h2>
  <p>Send us a WhatsApp message or email with:</p>
  <ul><li>Your name and phone number</li><li>Qualification / ITI trade</li><li>Years of experience and type of work done</li><li>Where you currently live</li></ul>
 </article>
 <aside><div class="card"><h3>Apply now</h3>
  <a class="btn btn-red" href="https://wa.me/919594667999?text=Hello%20Safeline%20Electricals%2C%20I%20want%20to%20apply%20for%20a%20job.%20Name%3A%20%2C%20Qualification/ITI%20trade%3A%20%2C%20Experience%3A%20%2C%20Location%3A%20" target="_blank" rel="noopener"><svg class="i"><use href="#i-wa"/></svg>Apply on WhatsApp</a>
  <a class="btn btn-line" href="mailto:safelineelectricals@gmail.com?subject=Job%20application">Email your CV</a>
  <p style="color:var(--mute);font-size:14px;margin:12px 0 0">safelineelectricals@gmail.com</p>
 </div></aside>
</div></section>"""
# Job openings. One entry per job: the careers listing card, the job's own page
# (<slug>.php) and its JobPosting structured data are all built from this data.
# A job is shown while "open" is True and today (IST) is on or before
# "valid_through". To close a job early (filled), set "open": False. A closed job
# leaves the listing and the sitemap; its page stays up as "closed", noindex,
# with no JobPosting markup.
JOB_LOCATION = "Taloja MIDC, Navi Mumbai"
JOB_ADDRESS = {"@type": "PostalAddress", "streetAddress": "MIDC Taloja Industrial Area", "addressLocality": "Navi Mumbai",
               "addressRegion": "Maharashtra", "postalCode": "410208", "addressCountry": "IN"}
JOBS = [
    {"slug": "electrical-supervisor-job-navi-mumbai", "title": "Electrical Supervisor", "open": True,
     "date_posted": "2026-12-15", "valid_through": "2027-03-15", "pay": (25000, 35000),
     "card": [("Job timings", "9:30 AM – 6:30 PM, Mon – Sat"), ("Interviews", "11:00 AM – 4:00 PM, Mon – Sat"),
              ("Work", "Supervise site teams on industrial electrical projects")],
     "facts": [("Experience", "Experienced candidates only – freshers are not considered"), ("Qualification", "ITI (minimum)"),
               ("Job timings", "9:30 AM – 6:30 PM, Mon – Sat"), ("Interviews", "11:00 AM – 4:00 PM, Mon – Sat")],
     "work": ["Supervise site teams on industrial electrical projects"],
     "who": ["Minimum qualification: ITI", "Experienced candidates only – freshers are not considered"],
     "hours": "9:30 AM – 6:30 PM, Mon – Sat", "months": None},
    {"slug": "iti-electrician-job-navi-mumbai", "title": "ITI Electrician", "open": True,
     "date_posted": "2026-12-15", "valid_through": "2027-03-15", "pay": (20000, 30000),
     "card": [("Experience", "1 – 2 years"), ("Eligibility", "10th pass + ITI Electrician. English not required."),
              ("Work", "Site installation, cabling, panel and maintenance work")],
     "facts": [("Experience", "1 – 2 years"), ("Eligibility", "10th pass + ITI Electrician. English not required.")],
     "work": ["Site installation, cabling, panel and maintenance work"],
     "who": ["10th pass + ITI Electrician", "1 – 2 years of experience", "English not required"],
     "hours": None, "months": 12},
]
def job_open(j): return j["open"] and TODAY_IST <= j["valid_through"]
OPEN_JOBS = [j for j in JOBS if job_open(j)]
def inr(n): return f"₹{n:,}"
def job_pay(j): return f"{inr(j['pay'][0])} – {inr(j['pay'][1])}"
def nice_date(d): dt = datetime.strptime(d, "%Y-%m-%d"); return f"{dt.day} {dt:%b %Y}"
def job_cards():
    if not OPEN_JOBS:
        return '<p>There are no open positions right now. You can still send us your CV.</p>'
    out = ['<div class="jobs">']
    for j in OPEN_JOBS:
        dl = "\n".join(f"    <dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in j["card"])
        out.append(f"""  <article class="job">
   <span class="jtag">Full-time · On-site</span>
   <h3><a href="{j['slug']}{EXT}">{esc(j['title'])}</a></h3>
   <p class="jloc">{JOB_LOCATION}</p>
   <p class="jpay">{job_pay(j)} <small>/ month</small></p>
   <dl>
{dl}
   </dl>
   <div class="jbtns">
    <button type="button" class="btn btn-red" data-apply="{esc(j['title'])}">Quick apply</button>
    <a class="btn btn-line" href="{j['slug']}{EXT}">View job details</a>
   </div>
  </article>""")
    out.append(" </div>")
    return "\n".join(out)
JOB_DIALOG_TPL = r"""<dialog class="ja" id="ja" aria-labelledby="ja-h">
 <form id="ja-f" method="dialog" novalidate>
  <div class="ja-head"><div><h2 id="ja-h">Apply</h2><p id="ja-sub">Takes under a minute.</p></div><button type="button" class="ja-x" id="ja-x" aria-label="Close">×</button></div>
  <hr class="ja-sep">
  <label>Position <i>*</i>
   <select id="ja-role">__OPTIONS__</select></label>
  <div class="row">
   <label>Full name <i>*</i><input id="ja-n" autocomplete="name"></label>
   <label>Mobile number <i>*</i><input id="ja-p" type="tel" inputmode="tel" autocomplete="tel"></label>
  </div>
  <div class="row">
   <label>Qualification <i>*</i>
    <select id="ja-q"><option value="">Select…</option><option>ITI Electrician</option><option>ITI (other trade)</option><option>Diploma – Electrical</option><option>B.E. / B.Tech – Electrical</option></select></label>
   <label>Experience <i>*</i>
    <select id="ja-x2"><option value="">Select…</option><option>1 – 2 years</option><option>3 – 5 years</option><option>5+ years</option></select></label>
  </div>
  <label>Where do you live? <i>*</i><input id="ja-l" placeholder="e.g. Kharghar, Panvel, Taloja"></label>
  <label>About your work <span style="font-weight:400;color:var(--mute)">(optional)</span><textarea id="ja-m" placeholder="Type of sites, panels, HT/LT work, current company…"></textarea></label>
  <p class="err" id="ja-err" role="alert"></p>
  <div class="ja-send">
   <button type="submit" class="btn btn-red" value="wa"><svg aria-hidden="true" focusable="false" class="i"><use href="#i-wa"/></svg>Send on WhatsApp</button>
   <button type="submit" class="btn btn-line" value="mail"><svg aria-hidden="true" focusable="false" class="i"><use href="#i-mail"/></svg>Send by email</button>
  </div>
  <p class="note">Sending by email? Attach your CV in the email before you send it.</p>
 </form>
</dialog>"""
def job_dialog(jobs):
    opts = "".join(f"<option>{esc(j['title'])}</option>" for j in jobs)
    return JOB_DIALOG_TPL.replace("__OPTIONS__", opts)
CAREERS_BODY = CAREERS_BODY.replace("__JOB_CARDS__", job_cards()).replace("__JOB_DIALOG__", job_dialog(OPEN_JOBS) if OPEN_JOBS else "")
COMPANY_PARA = "Safeline Electricals has carried out electrical, mechanical and civil work since 1997 for government bodies, PSUs and private industry across Navi Mumbai, Thane and Raigad. Our teams work on substations, HT and LT cabling, panels, earthing and maintenance at industrial sites."
def job_summary(j):
    return f"Safeline Electricals is hiring an {j['title']} for full-time, on-site work at {JOB_LOCATION}. Salary: {job_pay(j)} per month."
def job_sections(j):
    """Visible job description; the same HTML is used as the JobPosting description."""
    li = lambda xs: "<ul>" + "".join(f"<li>{esc(x)}</li>" for x in xs) + "</ul>"
    hours = f"<p>Job timings: {esc(j['hours'])}.</p>" if j["hours"] else ""
    return (f"<h2>About the job</h2><p>{esc(job_summary(j))}</p>{hours}"
            f"<h2>What you will do</h2>{li(j['work'])}"
            f"<h2>Who can apply</h2>{li(j['who'])}"
            f"<h2>About Safeline Electricals</h2><p>{esc(COMPANY_PARA)}</p>")
def job_ld(j):
    ld = {"@type": "JobPosting", "title": j["title"], "description": job_sections(j),
          "datePosted": j["date_posted"], "validThrough": j["valid_through"], "employmentType": "FULL_TIME",
          "hiringOrganization": {"@type": "Organization", "name": "Safeline Electricals", "sameAs": SITE, "logo": SITE + "img/logo-header.png"},
          "jobLocation": {"@type": "Place", "address": JOB_ADDRESS},
          "baseSalary": {"@type": "MonetaryAmount", "currency": "INR",
                         "value": {"@type": "QuantitativeValue", "minValue": j["pay"][0], "maxValue": j["pay"][1], "unitText": "MONTH"}},
          "educationRequirements": {"@type": "EducationalOccupationalCredential", "credentialCategory": "professional certificate"},
          "url": SITE + j["slug"] + ".php"}
    if j["hours"]: ld["workHours"] = j["hours"]
    if j["months"]: ld["experienceRequirements"] = {"@type": "OccupationalExperienceRequirements", "monthsOfExperience": j["months"]}
    return ld
def job_page(j):
    is_open = job_open(j)
    facts = [("Job type", "Full-time · On-site"), ("Location", f"{JOB_LOCATION}, Maharashtra 410208"), ("Salary", f"{job_pay(j)} per month")] + j["facts"]
    dl = "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in facts)
    dates = (f'<p class="meta">Posted <time datetime="{j["date_posted"]}">{nice_date(j["date_posted"])}</time> · '
             f'Open until <time datetime="{j["valid_through"]}">{nice_date(j["valid_through"])}</time></p>')
    wa = "https://wa.me/919594667999?text=" + urllib.parse.quote(f"Hello Safeline Electricals, I want to apply for the {j['title']} job. Name: , Qualification/ITI trade: , Experience: , Location: ")
    mail = "mailto:safelineelectricals@gmail.com?subject=" + urllib.parse.quote(f"Job application: {j['title']}")
    if is_open:
        apply_main = (f'<h2>How to apply</h2><p>Use <b>Quick apply</b> to fill a short form and send it to us on WhatsApp or by email, or message us on WhatsApp or email your CV directly. Send:</p>'
                      '<ul><li>Your name and phone number</li><li>Qualification / ITI trade</li><li>Years of experience and type of work done</li><li>Where you currently live</li></ul>')
        aside = (f'<aside><div class="card"><h3>Apply for this job</h3>'
                 f'<button type="button" class="btn btn-red" data-apply="{esc(j["title"])}">Quick apply</button>'
                 f'<a class="btn btn-line" href="{esc(wa)}" target="_blank" rel="noopener"><svg class="i"><use href="#i-wa"/></svg>Apply on WhatsApp</a>'
                 f'<a class="btn btn-line" href="{esc(mail)}">Email your CV</a>'
                 f'<p style="color:var(--mute);font-size:14px;margin:12px 0 0">safelineelectricals@gmail.com</p></div></aside>')
        status = dates
    else:
        apply_main, aside = "", ""
        status = f'<p class="jclosed"><b>This position is closed.</b> See <a href="careers{EXT}">current openings</a>.</p>'
    body = (f'<section class="band"><div class="wrap sv-main">\n <article class="jobd">\n  {status}\n  <dl class="jfacts">{dl}</dl>\n  '
            f'{job_sections(j)}\n  {apply_main}\n  <p><a href="careers{EXT}">← All open positions</a></p>\n </article>\n {aside}\n</div></section>\n'
            + (job_dialog([j]) if is_open else ""))
    title = f"{j['title']} Job in Taloja MIDC, Navi Mumbai | Safeline Electricals"
    meta = f"{j['title']} job at Safeline Electricals, {JOB_LOCATION}. Full-time, on-site. Salary {job_pay(j)} per month. Apply on WhatsApp or by email."
    page = simple_page(j["slug"], title, meta, f"{j['title']} – {JOB_LOCATION}", job_summary(j), body,
                       extra_js=CAREERS_JS if is_open else "", contact=False, crumb=j["title"], mid=("Careers", "careers"),
                       ld_extra=[job_ld(j)] if is_open else None, noindex=not is_open)
    return page

EXTRA_PAGES = ["services", "electrical-contractor-in-mumbai", "electrical-contractor-in-thane", "electrical-contractor-in-raigad", "electrical-contractor-in-maharashtra", "calculators", "power-factor-calculator", "ht-lt-connection-check", "load-calculator", "careers", "profile", "contact", "clients", "statuary", "tools", "product", "blog", "privacy-policy"] + [j["slug"] for j in OPEN_JOBS] + [g["slug"] for g in PUB_GUIDES]
def band(inner, soft=False): return f'<section class="band"{" style=\"background:var(--soft)\"" if soft else ""}><div class="wrap">{inner}</div></section>'
REG_ROWS = [("Government electrical contractor licence","MC-11434 (A-Class)"),("P.W.D. registration","Class “A” (unlimited value of work)"),
            ("MSME certificate","MH27A0057241"),("Udyam registration","Micro enterprise"),("NSIC certificate","NSIC/MUM-AD/GP/RS/S-108MH"),
            ("PF & ESIC","Registered"),("Bank solvency","₹1 crore"),("Constitution","Partnership firm"),("Established","February 1997")]
def reg_table(): return '<table>' + "".join(f"<tr><th>{esc(a)}</th><td>{esc(b)}</td></tr>" for a, b in REG_ROWS) + "</table>"
def about_body():
    return band(f"""<div class="ab">
 <div class="prose">
  <h2 style="margin-top:0">Our story</h2>
  <p>Safeline Electricals was established in February 1997 in the MIDC Taloja Industrial Area, Navi Mumbai, by Harish Madavi. What began as a two-person team has grown into an electrical contracting firm with over 25 years of experience in electrical, mechanical and civil work.</p>
  <p>We have completed projects for central and state government bodies, public sector undertakings and private industry, mainly across Navi Mumbai, Mumbai, Thane and Raigad, and in other states depending on scope.</p>
  <div class="dir"><img class="dir-photo" src="img/harish-madavi.png" alt="Harish Madavi – Founder &amp; Director, Safeline Electricals" width="112" height="112" loading="lazy" decoding="async"><div><b>Harish Madavi</b><span>Founder &amp; Director</span></div></div>
  <h2>What we do</h2>
  <p>HT and LT electrical contracting for industry: <a href="{u('electrical-substation-installation-navi-mumbai')}">substations</a>, <a href="{u('transformer-installation-navi-mumbai')}">transformers</a>, <a href="{u('ht-lt-cable-upto-33kv')}">HT/LT cabling up to 33 kV</a>, <a href="{u('lt-panels-supplying-navi-mumbai')}">L.T. panels</a>, <a href="{u('earthing-system-installation-navi-mumbai')}">earthing</a>, <a href="{u('liasoning-work-MSEDCL-PWD-navi-mumbai')}">MSEDCL and PWD liaisoning</a> and <a href="{u('amc-electrical-contractors-navi-mumbai')}">electrical AMC</a>. <a href="services{EXT}">See all services</a>.</p>
  <h2>Who we work for</h2>
  <p>Indian Oil, MIDC, SAIL, Central and Maharashtra State Warehousing Corporations, and private industry including Asian Paints, Exide Industries and Deepak Fertilizers. <a href="clients{EXT}">See our clients</a>.</p>
 </div>
 <div>
  <h3>Registrations</h3>{reg_table()}
  <p style="margin-top:14px"><a class="btn btn-line" style="color:var(--acc)" href="statuary{EXT}">Statutory details</a> <a class="btn btn-line" style="color:var(--acc)" href="tools{EXT}">Tools &amp; plant</a></p>
  <p style="margin-top:8px"><a class="btn btn-red" href="#contact" data-svc="Company profile / vendor registration documents">Request company profile</a></p>
 </div></div>""") + band(gallery_html(), soft=True)
def gallery_html():
    items = "".join(f'<li><figure><img src="img/photos/stock/{f if "." in f else f + ".webp"}" alt="{esc(c)}" width="800" height="500" loading="lazy" decoding="async"><figcaption>{esc(c)}</figcaption></figure></li>' for f, c in PG.GALLERY)
    return f'<h2>Electrical, mechanical and civil work</h2><p class="meta">Examples of the kind of work we carry out on industrial sites across Navi Mumbai, Thane and Raigad</p><ul class="gal">{items}</ul>'
def contact_body():
    return band(f"""<div class="g3">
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
<p style="margin-top:28px;color:var(--mute)">Work for these organisations has included substations, HT/LT cabling, panels, earthing, lighting, liaisoning and maintenance across <a href="electrical-contractor-in-mumbai{EXT}" style="color:var(--acc)">Mumbai</a>, Navi Mumbai, Thane and Raigad. See our <a href="statuary{EXT}" style="color:var(--acc)">statutory details</a>, <a href="calculators{EXT}" style="color:var(--acc)">free calculators</a>, or <a href="#contact" style="color:var(--acc)">request a quote</a>.</p>""")
def statutory_body():
    return band(f"""<div class="ab"><div>{reg_table()}</div>
<div class="prose"><h2 style="margin-top:0">Certificates and documents</h2>
<p>Copies of our electrical contractor licence, registrations and other statutory documents are available for vendor registration and tender submissions.</p>
<p><a class="btn btn-red" href="#contact" data-svc="Company profile / vendor registration documents">Request documents</a></p>
<p class="meta">See also <a href="tools{EXT}">tools &amp; plant</a> and <a href="profile{EXT}">about us</a>.</p></div></div>""")
def tools_body():
    rows = "".join(f"<tr><td>{i}</td><td>{esc(n)}</td><td style=\"text-align:right\">{q}</td><td>{esc(un)}</td></tr>" for i, (n, q, un) in enumerate(PG.TOOLS, 1))
    return band(f"""<div class="ab"><div class="scroll"><table class="stack"><thead><tr><th>Sr.</th><th>Tool / equipment</th><th style="text-align:right">Qty</th><th>Unit</th></tr></thead>{rows}</table></div>
<div class="prose"><h2 style="margin-top:0">Testing instruments</h2>
<p>Our teams carry their own testing equipment, including 5 meggers (insulation testers), 3 earth testers, 7 multimeters, 10 tong testers and 5 continuity testers – used for testing and commissioning, <a href="{u('earthing-system-installation-navi-mumbai')}">earthing tests</a> and <a href="{u('amc-electrical-contractors-navi-mumbai')}">AMC</a> visits.</p>
<h2>Equipment on hire</h2><p>Our 13 m <a href="{u('truck-mounted-boom-lift-rental-service-for-industrial')}">truck-mounted boom lift</a> is available on rent with operator.</p></div></div>""")
PRODUCT_CSS = """
.catalog{padding:18px max(5vw,16px) 42px}
.catalog-title{display:flex;align-items:center;gap:16px;margin-bottom:18px;line-height:1.3}
.catalog-title h1{font-size:clamp(30px,3.5vw,46px);margin:0}
.product-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.product-link{display:flex;flex-direction:column;border:1px solid #cbd3cd;border-radius:11px;padding:3px;color:var(--ink);text-decoration:none}
.product-link:hover,.product-link:focus-visible,.product-info:target{outline:2px solid #08751c;outline-offset:2px}
.product-link span{position:relative;padding:8px 32px 10px 10px;font-size:15px;line-height:1.35;flex:1}
.product-link strong{display:block;font:800 clamp(19px,1.8vw,25px)/1.2 Archivo,sans-serif;margin-bottom:2px}
.product-link svg{position:absolute;right:8px;top:calc(50% - 12px);color:#08751c}
.product-link img{width:100%;height:clamp(135px,min(18vw,calc(50svh - 190px)),245px);object-fit:cover;border-radius:8px}
.product-details{margin-top:36px}
.product-info{scroll-margin-top:100px;padding:18px;border:1px solid #dae2dc;border-radius:10px}
.product-info h2{font-size:20px}
.product-info .plist{columns:1}
@media(max-width:800px){
.catalog{padding:14px 10px 30px}
.catalog-title{gap:10px;font-size:13px}
.product-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.product-link span{font-size:12px;padding:6px 4px 8px}
.product-link strong{font-size:clamp(15px,4vw,20px);padding-right:18px;min-height:2.4em}
.product-link svg{width:17px;right:1px;top:4px}
.product-link img{height:30vw}
.product-details{grid-template-columns:1fr}
}
"""

def product_body():
    lighting, ht, power, poles = (items for _, items in PG.PRODUCTS)
    categories = [
        ("street", "Street lighting", "LED street light fixtures", "products/led-streetlight.jpg", lighting[:1]),
        ("mast", "High-mast lighting", "Masts and floodlights", "photos/high-mast.webp", lighting[-1:]),
        ("industrial", "Industrial lighting", "High bay and flameproof fittings", "photos/stock/high-mast-lamp.jpg", lighting[1:-1]),
        ("switchgear", "HT switchgear", "Ring main units and protection", "photos/stock/electrical-switchgear-bay.jpg", ht),
        ("distribution", "Power distribution", "Distribution equipment", "photos/stock/outdoor-transformer-unit.jpg", power),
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
        details.append(f'<section class="product-info" id="{key}" tabindex="-1"><h2>{esc(title)}</h2><ul class="plist">{li}</ul></section>')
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
    return f"""<div class="catalog"><div class="wrap">
<div class="catalog-title"><h1>Products</h1>Supply only or with installation</div>
<div class="product-grid">{"".join(cards)}</div>
<div class="product-grid product-details">{"".join(details)}</div>
<h2 style="margin-top:44px">Featured equipment &amp; materials</h2>
<ul class="gal">{gal}</ul>
<p style="margin-top:26px"><a class="btn btn-red" href="#contact" data-svc="Product supply">Request a supply quotation</a></p></div></div>"""
def guide_card(g):
    tag = PG.GUIDE_TAGS.get(g["slug"], "Guide")
    return (f'<article class="scard"><div><p class="meta"><span class="gtag">{esc(tag)}</span>{g["minutes"]} min read</p>'
            f'<h3><a href="{g["slug"]}{EXT}">{esc(g["h1"][0].upper() + g["h1"][1:])}</a></h3>'
            f'<p>{esc(g["short"])}</p>'
            f'<p class="scfoot" aria-hidden="true"><span>Read guide →</span>'
            f'<span class="gdate">{esc(g.get("date", PG.UPDATED))}</span></p></div></article>')
def blog_body():
    cards = "".join(php_gate_card(g, guide_card(g)) for g in BUILD_GUIDES)
    return band(f'<div class="scards scards-blog">{cards}</div><p style="margin-top:24px;color:var(--mute)">Also useful: our <a href="load-calculator{EXT}" style="color:var(--acc)">load &amp; transformer size calculator</a>.</p>')
DEFAULT_GUIDE_CTA = '''<div class="ctabox"><h2>Need help with this?</h2><p>Talk to our engineer about your site – we handle the work and the approvals.</p><a class="btn btn-red" href="#contact" data-svc="Liaisoning – MSEDCL &amp; PWD">Ask our engineer</a></div>'''
def guide_page(g):
    canon = SITE + g["slug"] + ".php"
    d = g.get("date", PG.UPDATED)
    secs = "".join(f"<h2>{esc(h)}</h2>{fill(b)}" for h, b in g["sections"])
    c = g.get("cta")
    ctabox = (f'<div class="ctabox"><h2>{esc(c["h2"])}</h2><p>{fill(c["p"])}</p>'
              f'<a class="btn btn-red" href="#contact" data-svc="{c["svc"]}">{esc(c.get("btn", "Ask our engineer"))}</a></div>') if c else DEFAULT_GUIDE_CTA
    src = "".join(f'<li><a href="{esc(url)}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, url in g["sources"])
    body = band(f"""<article class="prose"><p class="meta">By Safeline Electricals · Published {esc(d)} · {g["minutes"]} min read</p>
{secs}
{ctabox}
<div class="src"><h2 style="font-size:18px;margin-top:0">Sources</h2><ul>{src}</ul>
<p class="meta">This guide is general information. Rules and limits change – confirm current requirements with MSEDCL or the Electrical Inspector before you apply.</p></div></article>""")
    art = {"@type":"Article","headline":g["h1"],"description":g["meta"],"author":{"@id":SITE+"#business"},"publisher":{"@id":SITE+"#business"},"dateModified":"2026-12-01","mainEntityOfPage":canon,"image":SITE+"img/og-image.jpg"}
    return simple_page(g["slug"], g["title"], g["meta"], g["h1"][0].upper() + g["h1"][1:], g["intro"], body, crumb=g["h1"][0].upper() + g["h1"][1:].split(":")[0], ld_extra=[art], mid=("Guides","blog"))
PRIVACY = f"""<section class="band"><div class="wrap"><article class="prose">
<p class="meta">Last updated: {PG.UPDATED}</p>
<h2 style="margin-top:.6em">Who we are</h2><p>This website is run by Safeline Electricals, Plot No. ISP-10, MIDC Taloja Industrial Area, Navi Mumbai 410208, Maharashtra. Contact: <a href="mailto:safelineelectricals@gmail.com">safelineelectricals@gmail.com</a>, +91 93721 56520.</p>
<h2>What we collect</h2><ul>
<li><b>Enquiry form:</b> your name, company, phone number, email, the service you need, site location, approximate load, timeline, how you heard about us and your message.</li>
<li><b>WhatsApp, phone and email:</b> what you choose to send us, such as messages, drawings and documents.</li>
<li><b>Website use:</b> anonymous statistics such as pages visited, device type and approximate location, collected through Google Tag Manager and Google Analytics using cookies.</li>
<li><b>Job applications:</b> the details and CV you send us.</li></ul>
<h2>Why we use it</h2><p>Only to reply to your enquiry, prepare quotations, carry out and follow up on the work you ask for, consider job applications, and understand how the website is used so we can improve it. We do not sell your details or use them for unrelated marketing.</p>
<h2>Your consent</h2><p>By sending the form or contacting us, you agree to us using your details for these purposes. You can withdraw your consent at any time by writing to us; we will then stop using your details, except where we must keep records by law.</p>
<h2>Who can see it</h2><p>Our team handling your enquiry, and service providers that help us run the website, email and analytics (such as our web host and Google), only as needed to provide their service. We share information with authorities only when required by law.</p>
<h2>How long we keep it</h2><p>As long as needed to respond to you and to keep business and tax records, after which it is deleted.</p>
<h2>Your rights</h2><p>You can ask us to show, correct or delete the personal information we hold about you, or raise a concern about how we handle it, by emailing <a href="mailto:safelineelectricals@gmail.com">safelineelectricals@gmail.com</a>. We will respond as required under the Digital Personal Data Protection Act, 2023.</p>
<h2>Cookies</h2><p>Analytics cookies help us count visits and see which pages are useful. You can block or delete cookies in your browser settings; the site will still work.</p>
<h2>Changes</h2><p>We may update this policy. The date at the top shows the latest version.</p>
</article></div></section>"""
NOTFOUND = f"""<section class="band"><div class="wrap prose"><p>The page you are looking for may have moved or the address may be mistyped. Here are our main pages:</p>
<ul>
<li><a href="{HOME}">Home</a></li>
<li><a href="services{EXT}">All services</a></li>
<li><a href="electrical-substation-installation-navi-mumbai{EXT}">Substation Work (up to 33 kV)</a></li>
<li><a href="amc-electrical-contractors-navi-mumbai{EXT}">Electrical AMC</a></li>
<li><a href="lt-panels-supplying-navi-mumbai{EXT}">L.T. Panels</a></li>
<li><a href="msedcl-load-sanction-navi-mumbai{EXT}">MSEDCL Load Sanction</a></li>
<li><a href="earthing-system-installation-navi-mumbai{EXT}">Earthing System</a></li>
<li><a href="transformer-installation-navi-mumbai{EXT}">Transformer Installation</a></li>
<li><a href="calculators{EXT}">Free calculators</a></li>
<li><a href="contact{EXT}">Contact us</a> – or call <a href="tel:+919372156520">+91 93721 56520</a></li>
</ul></div></section>"""

def services_body():
    ids = {g: re.sub(r"[^a-z]+", "-", g.lower()).strip("-") for g in GROUPS}
    jump = '<nav class="sjump" aria-label="Service categories">' + "".join(f'<a href="#{ids[g]}">{esc(g)}</a>' for g in GROUPS) + "</nav>"
    out = []
    for g in GROUPS:
        cards = "".join(
            f'<article class="scard"><img src="img/photos/{PHOTO[x["slug"]] if "." in PHOTO[x["slug"]] else PHOTO[x["slug"]] + ".webp"}" alt="{esc(PHOTO_CAP[PHOTO[x["slug"]]])}" width="400" height="250" loading="lazy" decoding="async">'
            f'<div><h3><a href="{u(x["slug"])}">{esc(x["name"])}</a></h3><p>{esc(x["intro"])}</p><span aria-hidden="true">View details →</span></div></article>'
            + (f'<article class="scard"><img src="img/photos/stock/boom-lift-lighting-service.jpg" alt="Truck-mounted boom lift with a worker in the basket servicing a street light" width="400" height="250" loading="lazy" decoding="async">'
               f'<div><h3><a href="rent-boom-lift{EXT}">{esc(LIFT_NAME)}</a></h3><p>{esc(LIFT_INTRO)}</p><span aria-hidden="true">Get your price →</span></div></article>' if x["slug"] == LIFT_AFTER else "")
            for x in S if x["group"] == g)
        out.append(f'<section class="sgroup" id="{ids[g]}" aria-labelledby="{ids[g]}-h"><h2 id="{ids[g]}-h">{esc(g)}</h2><div class="scards">{cards}</div></section>')
    return f'<section class="band"><div class="wrap">{jump}{"".join(out)}<p style="margin-top:32px;font-size:17px">Need materials only? <a href="product{EXT}" style="color:var(--acc);font-weight:600">See the products we supply →</a></p></div></section>'


NAMES = {"n":"name","c":"company","p":"phone","e":"email","s":"service","l":"site","k":"load","t":"timeline","h":"source","m":"message"}
def polish(h):
    h = h.replace("light-dark(#173d1e,#9bd59b)", "var(--acc)").replace("light-dark(var(--g),#9bd59b)", "var(--acc)")
    h = h.replace("--acc:var(--acc)", "--acc:light-dark(#173d1e,#9bd59b)")
    h = re.sub(r'<svg(?![^>]*aria-hidden)(?![^>]*role="img")', '<svg aria-hidden="true" focusable="false"', h)
    h = re.sub(r'<thead>.*?</thead>', lambda m: m.group(0).replace("<th>", '<th scope="col">'), h, flags=re.S)
    h = h.replace("<th>", '<th scope="row">')
    for i, n in NAMES.items():
        h = h.replace(f'id="{i}"', f'id="{i}" name="{n}"', 1) if f'for="{i}"' in h or f'<label>' in h else h
    h = re.sub(r'<label>((?:(?!</label>).)*?)<(input|select|textarea) id="(\w+)"', r'<label for="\3">\1<\2 id="\3"', h, flags=re.S)
    for i in ("n", "p", "s"):
        h = h.replace(f'id="{i}"', f'id="{i}" aria-required="true"', 1) if f'for="{i}"' in h else h
    return h

if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, "img"))
for f in os.listdir(os.path.join(os.path.dirname(__file__), "img")):
    pass
shutil.rmtree(os.path.join(OUT, "img")); shutil.copytree(os.path.join(os.path.dirname(__file__), "img"), os.path.join(OUT, "img"))
open(os.path.join(OUT, "index" + EXT), "w", encoding="utf-8").write(polish(home_page()))
for s in S:
    open(os.path.join(OUT, u(s["slug"])), "w", encoding="utf-8").write(polish(service_page(s)))
open(os.path.join(OUT, "services" + EXT), "w", encoding="utf-8").write(polish(simple_page("services",
    f"Electrical Contracting Services in {LOC} | Safeline Electricals",
    f"All services of Safeline Electricals, A-Class licensed electrical contractor in {LOC}: substations, transformers, HT/LT cabling up to 33 kV, L.T. panels, earthing, MSEDCL liaisoning, electrical AMC, lighting and boom lift rental.",
    "Our services", f"HT and LT electrical works, approvals and maintenance for industry across {LOC} – choose a service for scope, specifications and FAQs.",
    services_body(), crumb="Services")))
def hub_body():
    cards = "".join(f'<article class="scard"><div><h3><a href="{sl}{EXT}">{esc(t)}</a></h3><p>{esc(d)}</p><span aria-hidden="true">Open →</span></div></article>' for sl, t, d in CL.CALC_HUB)
    return band(f'<div class="scards">{cards}</div><p class="meta" style="margin-top:20px">Free planning estimates. Our engineer confirms every figure after a site survey.</p>')
open(os.path.join(OUT, "calculators" + EXT), "w", encoding="utf-8").write(polish(simple_page("calculators",
    "Free Electrical Calculators – Power Factor, HT/LT, Load | Safeline Electricals", "Free calculators from Safeline Electricals, Navi Mumbai: power factor savings and APFC size, HT or LT connection check, and load & transformer size.",
    "Free electrical calculators", "Quick planning tools for plant owners and engineers in Maharashtra.", hub_body(), crumb="Calculators")))
pf_js = CL.PF_JS.replace("__PRICE__", json.dumps(CL.APFC_PRICE_PER_KVAR))
open(os.path.join(OUT, "power-factor-calculator" + EXT), "w", encoding="utf-8").write(polish(simple_page("power-factor-calculator",
    "Power Factor Calculator – Savings & APFC Panel Size | Safeline Electricals, Navi Mumbai",
    "Free power factor calculator: enter kWh and kVAh from your electricity bill to see your power factor, the extra you are billed each month, and the APFC capacitor size needed.",
    "Power factor savings calculator", "Find out how much a low power factor adds to your electricity bill, and the capacitor (APFC) panel size that fixes it.",
    fill(CL.PF_BODY), pf_js, crumb="Power factor calculator", mid=("Calculators","calculators"))))
open(os.path.join(OUT, "ht-lt-connection-check" + EXT), "w", encoding="utf-8").write(polish(simple_page("ht-lt-connection-check",
    "HT or LT Connection? Quick Check for MSEDCL Supply | Safeline Electricals",
    "Free quick check: enter your load in kVA to see the likely MSEDCL supply voltage (LT, 11, 22 or 33 kV), the transformer and equipment your site needs, and the documents to keep ready.",
    "HT or LT connection? Quick check", "Enter your load to see the likely supply voltage, what your site will need and the documents to keep ready.",
    fill(CL.HTLT_BODY), CL.HTLT_JS, crumb="HT or LT check", mid=("Calculators","calculators"))))
open(os.path.join(OUT, "load-calculator" + EXT), "w", encoding="utf-8").write(polish(simple_page("load-calculator",
    f"Electrical Load & Transformer Size Calculator | Safeline Electricals, Navi Mumbai",
    "Estimate your connected load, maximum demand (kVA) and transformer size before applying for an MSEDCL new connection or load enhancement. Free tool by Safeline Electricals, Navi Mumbai.",
    "Electrical load & transformer size calculator", "A quick planning estimate of your connected load, maximum demand and transformer size – before you apply for a new connection or load enhancement.",
    CALC_BODY.replace("{u_msedcl}", u("msedcl-load-sanction-navi-mumbai")).replace("{u_insp}", u("electrical-inspector-approval-navi-mumbai")), CALC_JS, crumb="Load calculator", mid=("Calculators","calculators"))))
MUMBAI_FAQ = [
    ("Do you execute electrical contracting projects in Greater Mumbai as well as Navi Mumbai?",
     "Yes. While our workshop and head office are in Taloja MIDC, Navi Mumbai, our teams execute HT/LT installations, substations, panel upgrades and electrical AMC across Mumbai including Andheri MIDC, Marol, Saki Naka, Kurla, Wadala, Sewri, Mazgaon, Chembur and Trombay."),
    ("What licences and registrations do you hold for Mumbai industrial & PSU tenders?",
     "Safeline Electricals holds Government Electrical Contractor Licence MC-11434 (A-Class), PWD Class 'A' registration, MSME / Udyam and NSIC registration, and ₹1 crore bank solvency, established since 1997."),
    ("Can you handle HT substations, LT panels and Electrical Inspector approvals in Mumbai?",
     "Yes. We undertake 11 kV / 22 kV / 33 kV substations, transformer erection, RMUs, LT & APFC panels, earthing systems, Electrical Inspector plan & charging approvals, and utility liaisoning."),
    ("Do you provide annual electrical maintenance (AMC) for Mumbai factories and warehouses?",
     "Yes. We provide preventive and breakdown AMC for factories, commercial complexes, oil/chemical terminals and warehouses across Mumbai, Navi Mumbai and Thane."),
]

def mumbai_body():
    svcs = "".join(f'<li><a href="{u(s["slug"])}">{esc(s["name"])}</a></li>' for s in S[:12])
    return (
        band(f"""<div class="ab"><div class="prose">
<h2 style="margin-top:0">Industrial, commercial &amp; PSU electrical works in Mumbai</h2>
<p>Safeline Electricals is a Government <b>A-Class licensed electrical contractor</b> (Licence <b>MC-11434</b>, est. 1997) executing HT and LT electrical projects up to <b>33 kV</b> across <b>Greater Mumbai</b>, Navi Mumbai, Thane and Raigad. We have delivered terminal, substation and maintenance works in Mumbai—including for <b>Indian Oil Corporation Ltd. at Wadala</b>—alongside leading PSU and industrial clients.</p>
<h3>Mumbai industrial &amp; commercial zones we serve</h3>
<ul>
<li><b>Western &amp; Central Suburbs:</b> Andheri MIDC (SEEPZ), Marol, Saki Naka, Chakala, Kurla, Powai, Vikhroli, Bhandup and Mulund</li>
<li><b>Harbour, Eastern &amp; South Mumbai Belt:</b> Wadala, Chembur, Trombay, Mahul, Sewri, Mazgaon, Byculla and Nariman Point / BKC commercial setups</li>
<li><b>MMR Industrial Corridors:</b> Taloja MIDC, TTC (Turbhe, Mahape, Rabale, Pawne), Kalamboli, Dronagiri and Thane-Belapur belt</li>
</ul>
<h3>Core electrical services</h3>
<ul class="plist">{svcs}</ul>
<p style="margin-top:16px">See <a href="services{EXT}">all 18 services</a>, check your load with our <a href="calculators{EXT}">free electrical calculators</a>, or review our <a href="clients{EXT}">PSU and industrial clients</a>.</p>
</div>
<div>
{reg_table()}
<div class="card2" style="margin-top:18px">
<h3 style="margin-top:0">Credentials for Mumbai vendor registration</h3>
<p class="meta">Govt. Licence MC-11434 (A-Class) · PWD Class “A” · NSIC &amp; MSME registered · ₹1 crore bank solvency · Est. 1997.</p>
<p style="margin:12px 0 0"><a class="btn btn-red" href="#contact" data-svc="Mumbai electrical contracting enquiry">Request a quote</a> <a class="btn btn-line" style="color:var(--acc)" href="statuary{EXT}">Statutory details</a></p>
</div>
</div></div>""")
        + f'<section class="band" style="padding-top:0"><div class="wrap" style="max-width:820px"><h2>Frequently asked questions – Mumbai electrical projects</h2>{faq_html(MUMBAI_FAQ)}</div></section>'
    )

MUMBAI_TITLE = "Top Electrical Contractor in Mumbai | Govt. A-Class Licensed | Safeline Electricals"
MUMBAI_META = "Top Government A-Class licensed electrical contractor in Mumbai (MC-11434, est. 1997). HT/LT works up to 33 kV, substations, LT panels, earthing, MSEDCL/PWD liaisoning and AMC across Andheri MIDC, Marol, Wadala, Chembur, Trombay & Greater Mumbai."
MUMBAI_LD = [
    {"@type": "Service", "name": "Electrical Contracting Services in Mumbai", "serviceType": "A-Class HT & LT Electrical Contracting",
     "description": MUMBAI_META, "provider": {"@id": SITE + "#business"},
     "areaServed": ["Mumbai", "Andheri MIDC", "Wadala", "Chembur", "Trombay", "Navi Mumbai", "Thane", "Raigad", "Maharashtra"],
     "url": SITE + "electrical-contractor-in-mumbai.php"},
    faq_ld(MUMBAI_FAQ),
]

def W(name, html_): open(os.path.join(OUT, name + EXT), "w", encoding="utf-8").write(polish(html_))
W("electrical-contractor-in-mumbai", simple_page("electrical-contractor-in-mumbai", MUMBAI_TITLE, MUMBAI_META,
  "Top A-Class Electrical Contractor in Mumbai",
  "Govt. A-Class licensed (MC-11434) HT & LT electrical contractor serving factories, warehouses, commercial buildings and PSUs across Andheri MIDC, Marol, Wadala, Chembur, Trombay & Greater Mumbai.",
  mumbai_body(), crumb="Mumbai Electrical Contractor", ld_extra=MUMBAI_LD))

THANE_FAQ = [
    ("How do MSEDCL load sanctions work for factories and godowns in Thane and Bhiwandi?",
     "Thane district and Bhiwandi industrial/logistics parks fall under MSEDCL's Thane and Kalyan zones, largely fed at 22 kV. We handle online WSS filing, feasibility follow-up, demand note clearance, Electrical Inspector plan & charging approvals, and test report submission up to 5000 KVA."),
    ("What is the typical timeline for a warehouse or cold-storage HT connection in Bhiwandi?",
     "Once MIDC/gram-panchayat occupancy papers and your load estimate are ready, LT connections typically energise within a few weeks, while 22 kV HT substations take 6–12 weeks depending on MSEDCL bay/line work and parallel Electrical Inspector clearances."),
    ("How fast can your AMC team reach Wagle Estate, Ambernath or Dombivli MIDC for a fault?",
     "Because our Taloja MIDC workshop is 25–45 minutes from Wagle Estate, Rabale, Dombivli, Ambernath and Badlapur MIDC via the Shilphata and Thane-Belapur corridors, our AMC crew mobilises quickly with meggers, earth testers and spare switchgear."),
    ("Do you handle 22 kV substation upgrades and LT/APFC panels for running Thane plants?",
     "Yes. We build and retrofit PCC, MCC and detuned APFC panels, add transformers, and schedule shutdown changeovers over weekends or planned maintenance windows so production is not disrupted."),
]

def thane_body():
    return (
        band(f"""<div class="ab"><div class="prose">
<h2 style="margin-top:0">Powering Thane engineering plants &amp; Bhiwandi logistics parks</h2>
<p>Thane's industrial landscape spans compact precision-engineering units in <b>Wagle Estate</b>, chemical and pharma plants in <b>Dombivli, Ambernath and Badlapur MIDC</b>, and sprawling e-commerce warehouses and cold storages across <b>Bhiwandi and Ghodbunder Road</b>. Safeline Electricals (est. Feb 1997, Govt. A-Class Licence <b>MC-11434</b>) supports these belts with turnkey 22 kV substations, warehouse power distribution, and fast-response <a href="{u('amc-electrical-contractors-navi-mumbai')}">electrical AMC</a>.</p>
<h3>Where we work across Thane district</h3>
<ul>
<li><b>Thane City &amp; Thane-Belapur:</b> Wagle Industrial Estate, Kolshet, Ghodbunder Road, and adjoining TTC/Rabale units</li>
<li><b>Bhiwandi Logistics &amp; Cold-Chain Corridor:</b> Padgha, Dapode, Mankoli and Anjurphata warehousing parks (high-bay lighting, dock power, DG AMF panels, Fire/CEI compliance)</li>
<li><b>Kalyan–Ambernath–Badlapur Belt:</b> Dombivli MIDC Phase I &amp; II, Ambernath MIDC (Additional &amp; Anand Nagar), and Badlapur MIDC</li>
</ul>
<h3>Key services for Thane &amp; Bhiwandi facilities</h3>
<ul>
<li><b><a href="{u('msedcl-load-sanction-navi-mumbai')}">MSEDCL Load Sanction &amp; Liaisoning</a>:</b> New HT/LT connections and load enhancements up to 5000 KVA under Thane and Kalyan MSEDCL circles</li>
<li><b>Warehouse &amp; Cold-Storage LT Distribution:</b> <a href="{u('lt-panels-supplying-navi-mumbai')}">MCC/PCC &amp; APFC panels</a>, <a href="{u('dg-set')}">DG sets</a>, RCCB/earth-leakage protection, and <a href="{u('truck-mounted-boom-lift-rental-service-for-industrial')}">13 m boom lift</a> high-bay maintenance</li>
<li><b>22 kV Substations &amp; Preventive AMC:</b> <a href="{u('transformer-installation-navi-mumbai')}">Transformer erection</a>, oil BDV filtration, <a href="{u('earthing-system-installation-navi-mumbai')}">earthing testing</a>, and annual <a href="{u('electrical-inspector-approval-navi-mumbai')}">CEI approvals</a></li>
</ul>
<p>Planning load capacity for a Thane unit or Bhiwandi godown? Try our <a href="load-calculator{EXT}">free load &amp; transformer calculator</a> or <a href="guide-warehouse-cold-storage-electrical-safety-navi-mumbai{EXT}">warehouse compliance guide</a>.</p>
</div>
<div>
{reg_table()}
<div class="card2" style="margin-top:18px">
<h3 style="margin-top:0">Fast mobilisation from Taloja MIDC</h3>
<p class="meta">230+ projects completed · 22 kV &amp; 33 kV expertise · Calibrated meggers, earth testers &amp; 13 m boom lift in-house.</p>
<p style="margin:12px 0 0"><a class="btn btn-red" href="#contact" data-svc="Thane / Bhiwandi electrical enquiry">Request a quote</a> <a class="btn btn-line" style="color:var(--acc)" href="tools{EXT}">Tools &amp; plant</a></p>
</div>
</div></div>""")
        + f'<section class="band" style="padding-top:0"><div class="wrap" style="max-width:820px"><h2>Thane &amp; Bhiwandi electrical FAQs</h2>{faq_html(THANE_FAQ)}</div></section>'
    )

THANE_TITLE = "Top Electrical Contractor in Thane | HT/LT, Substations & AMC | Safeline Electricals"
THANE_META = "Govt. A-Class electrical contractor in Thane & Bhiwandi (MC-11434, est. 1997). MSEDCL load sanction, 22 kV substations, warehouse/cold-storage LT panels, earthing & AMC across Wagle Estate, Dombivli, Ambernath & Badlapur MIDC."
THANE_LD = [
    {"@type": "Service", "name": "Electrical Contracting Services in Thane & Bhiwandi", "serviceType": "A-Class HT & LT Electrical Contracting",
     "description": THANE_META, "provider": {"@id": SITE + "#business"},
     "areaServed": ["Thane", "Bhiwandi", "Wagle Estate", "Dombivli MIDC", "Ambernath MIDC", "Badlapur MIDC", "Maharashtra"],
     "url": SITE + "electrical-contractor-in-thane.php"},
    faq_ld(THANE_FAQ),
]
W("electrical-contractor-in-thane", simple_page("electrical-contractor-in-thane", THANE_TITLE, THANE_META,
  "A-Class Electrical Contractor in Thane & Bhiwandi",
  "Serving manufacturing plants in Wagle Estate, Dombivli, Ambernath & Badlapur MIDC and logistics/cold-storage parks in Bhiwandi with HT/LT works, MSEDCL approvals and 22 kV AMC.",
  thane_body(), crumb="Thane Electrical Contractor", ld_extra=THANE_LD))

RAIGAD_FAQ = [
    ("Do you handle flameproof (FLP) electrical installations for chemical & pharma units in Raigad?",
     "Yes. Chemical, petrochemical and bulk-drug plants across Taloja, Patalganga, Roha and Mahad MIDC require Zone-1/Zone-2 flameproof lighting, FLP junction boxes, motors and armoured cabling. We supply and install certified FLP fittings to statutory safety norms."),
    ("How are you positioned to serve Patalganga, Khopoli, Roha and Mahad MIDC?",
     "Our head office and store are located directly inside MIDC Taloja (Raigad/Navi Mumbai belt), giving us direct highway access via the Mumbai–Pune Expressway and NH-66 to Panvel, Patalganga, Khopoli, Roha and Mahad MIDC."),
    ("Why do Raigad industrial sites often need chemical earthing instead of conventional pipe pits?",
     "Rocky or lateritic soil around Panvel, Khopoli and Raigad hills can push earth resistance high during dry months. Chemical earthing with low-resistance backfill maintains stable, compliant earth values year-round for 22/33 kV substations and process plants."),
    ("Can Safeline execute overhead lines, RMUs and complete 22/33 kV substations in Raigad?",
     "Yes. We execute 22/11 kV RMUs, outdoor/indoor substations, overhead line works up to 33 kV, HT cable trenching & jointing, and Electrical Inspector charging approvals across Raigad district."),
]

def raigad_body():
    return (
        band(f"""<div class="ab"><div class="prose">
<h2 style="margin-top:0">Headquartered in the Taloja–Raigad industrial corridor</h2>
<p>Unlike outstation contractors, Safeline Electricals operates directly out of <b>MIDC Taloja Industrial Area</b>—right in the heart of the <b>Panvel–Raigad</b> industrial belt. Since February 1997, heavy process plants, steel mills, chemical units, and PSU depots across Raigad have relied on our A-Class team (Licence <b>MC-11434</b>) for hazardous-area wiring, 22/33 kV substations, and round-the-clock maintenance.</p>
<h3>Raigad MIDC &amp; industrial zones we cover</h3>
<ul>
<li><b>Taloja, Panvel &amp; Kalamboli:</b> Taloja MIDC chemical/pharma units, Kalamboli steel market &amp; Police HQ, MSWC/CWC depots</li>
<li><b>Patalganga, Rasayani &amp; Khopoli:</b> Process plants, engineering works (including Namco Industries, Khopoli), and expressway industrial estates</li>
<li><b>Roha, Mahad &amp; Alibaug:</b> Roha MIDC and Mahad MIDC chemical clusters, plus PSU/research facilities in Alibaug (MIDC Alibaug division, IIG)</li>
</ul>
<h3>Specialised capabilities for Raigad process industries</h3>
<ul>
<li><b>Flameproof (FLP) &amp; Hazardous-Area Works:</b> Supply and installation of FLP fittings, glands, and process-plant cabling</li>
<li><b><a href="{u('earthing-system-installation-navi-mumbai')}">Chemical &amp; Substation Earthing</a>:</b> High-reliability copper/GI chemical earth pits engineered for rocky and coastal Raigad soil</li>
<li><b>22/33 kV Substations, <a href="{u('22-11-kv-rmu')}">RMUs</a> &amp; <a href="{u('overhead-line-works')}">Overhead Lines</a>:</b> Turnkey pole lines, HT metering kiosks, and <a href="{u('ht-joint-kit')}">22 kV joint kits</a></li>
<li><b><a href="{u('liasoning-work-MSEDCL-PWD-navi-mumbai')}">MSEDCL &amp; CEI Approvals</a>:</b> End-to-end liaisoning with Panvel/Pen MSEDCL circles and the Electrical Inspector</li>
</ul>
<p>Explore our <a href="product{EXT}">FLP &amp; substation products</a> or read our <a href="guide-taloja-ttc-midc-msedcl-power-connection-checklist{EXT}">Taloja &amp; MIDC power checklist</a>.</p>
</div>
<div>
{reg_table()}
<div class="card2" style="margin-top:18px">
<h3 style="margin-top:0">Local Taloja MIDC base</h3>
<p class="meta">Plot No. ISP-10, MIDC Taloja · 29+ years in Raigad · PWD Class “A” &amp; NSIC registered · ₹1 crore bank solvency.</p>
<p style="margin:12px 0 0"><a class="btn btn-red" href="#contact" data-svc="Raigad / Patalganga / Panvel electrical enquiry">Request a quote</a> <a class="btn btn-line" style="color:var(--acc)" href="clients{EXT}">Our Raigad &amp; PSU clients</a></p>
</div>
</div></div>""")
        + f'<section class="band" style="padding-top:0"><div class="wrap" style="max-width:820px"><h2>Raigad, Panvel &amp; Patalganga FAQs</h2>{faq_html(RAIGAD_FAQ)}</div></section>'
    )

RAIGAD_TITLE = "Electrical Contractor in Raigad, Panvel & Patalganga MIDC | Safeline Electricals"
RAIGAD_META = "Taloja MIDC-based Govt. A-Class electrical contractor serving Panvel, Kalamboli, Patalganga, Khopoli, Roha & Mahad MIDC in Raigad. 22/33 kV substations, FLP lighting, chemical earthing, overhead lines & CEI approvals."
RAIGAD_LD = [
    {"@type": "Service", "name": "Electrical Contracting Services in Raigad & Panvel", "serviceType": "A-Class HT & LT Electrical Contracting",
     "description": RAIGAD_META, "provider": {"@id": SITE + "#business"},
     "areaServed": ["Raigad", "Panvel", "Taloja MIDC", "Patalganga MIDC", "Khopoli", "Roha MIDC", "Mahad MIDC", "Alibaug", "Maharashtra"],
     "url": SITE + "electrical-contractor-in-raigad.php"},
    faq_ld(RAIGAD_FAQ),
]
W("electrical-contractor-in-raigad", simple_page("electrical-contractor-in-raigad", RAIGAD_TITLE, RAIGAD_META,
  "A-Class Electrical Contractor in Raigad & Panvel",
  "Headquartered in MIDC Taloja, delivering 22/33 kV substations, flameproof (FLP) installations, chemical earthing and MSEDCL approvals across Panvel, Patalganga, Khopoli, Roha & Mahad MIDC.",
  raigad_body(), crumb="Raigad Electrical Contractor", ld_extra=RAIGAD_LD))

MH_FAQ = [
    ("What project sizes and scopes does Safeline take up outside Mumbai & Navi Mumbai?",
     "Across Maharashtra, we focus on turnkey HT/LT industrial substations (up to 33 kV and 5000 KVA), multi-plant expansions, overhead/underground 33 kV line works, and government/PSU infrastructure tenders where full statutory licensing is required."),
    ("What does PWD Class 'A' (Unlimited Value) registration mean for government & PSU tenders?",
     "Our Maharashtra PWD Class 'A' electrical registration qualifies Safeline Electricals to bid for and execute state public works and PSU electrical contracts without an upper tender value cap, backed by ₹1 crore bank solvency and PF/ESIC compliance."),
    ("How do you handle material supply and site mobilisation in Pune, Nashik or Nagpur?",
     "We source CPRI/type-tested transformers, RMUs, HT/LT cables and fabricated panels directly from approved manufacturers for site delivery, deploy our licensed supervisors and testing instruments, and coordinate with the local MSEDCL circle and regional Electrical Inspector."),
    ("Can you execute civil and mechanical scope alongside electrical works on turnkey sites?",
     "Yes. In addition to core HT/LT electrical execution, we undertake selective substation civil foundations, cable trenching, pole/mast erection, and allied mechanical works so the client deals with a single accountable contractor."),
]

def maharashtra_body():
    return (
        band(f"""<div class="ab"><div class="prose">
<h2 style="margin-top:0">Pan-Maharashtra turnkey HT/LT &amp; 33 kV infrastructure execution</h2>
<p>Established in 1997, Safeline Electricals is a <b>PWD Class “A” (Unlimited Value)</b> and <b>Govt. A-Class (MC-11434)</b> electrical contractor equipped for turnkey industrial, PSU, and public-infrastructure projects across Maharashtra. Having delivered <b>230+ projects</b> for Maharatna PSUs, warehousing corporations, and multinational manufacturers, we take on multi-location and greenfield electrical contracts statewide.</p>
<h3>Maharashtra industrial corridors we serve</h3>
<ul>
<li><b>Pune Industrial Belt:</b> Chakan MIDC, Pimpri-Chinchwad, Ranjangaon, Talegaon and Kurkumbh</li>
<li><b>Nashik &amp; Marathwada:</b> Ambad &amp; Satpur MIDC (Nashik), Waluj &amp; Shendra MIDC (Chhatrapati Sambhajinagar / Aurangabad)</li>
<li><b>Vidarbha &amp; Western Maharashtra:</b> Butibori &amp; Hingna (Nagpur), Shiroli &amp; Gokul Shirgaon (Kolhapur), plus Satara and Sangli MIDC</li>
<li><b>Mumbai Metropolitan Region (MMR):</b> Mumbai, Navi Mumbai (Taloja, TTC), Thane, Bhiwandi and Raigad</li>
</ul>
<h3>Turnkey EPC &amp; statutory capabilities</h3>
<ul>
<li><b><a href="{u('electrical-substation-installation-navi-mumbai')}">11/22/33 kV Substations</a> &amp; <a href="{u('overhead-line-works')}">Overhead Line Works</a>:</b> Complete switchyards, VCB/RMU rooms, transformers, and 33 kV transmission/feeder lines</li>
<li><b>MSEDCL &amp; CEI Coordination Statewide:</b> Sanctioned loads up to 5000 KVA, <a href="{u('electrical-inspector-approval-navi-mumbai')}">Electrical Inspector plan &amp; charging clearances</a>, and Merc/MSEDCL compliance</li>
<li><b>Electrical + Allied Civil/Mechanical Scope:</b> Transformer plinths, RCC trenches, <a href="{u('high-mast-lighting')}">high-mast towers</a>, <a href="{u('cable-tray-laying-installation-in-navi-mumbai')}">cable tray racks</a>, and <a href="{u('dg-set')}">DG synchronisation</a></li>
</ul>
<p>Review our <a href="statuary{EXT}">statutory &amp; NSIC/MSME credentials</a>, <a href="clients{EXT}">PSU client list</a>, or <a href="guide-electrical-inspector-approval-maharashtra{EXT}">Maharashtra Electrical Inspector guide</a>.</p>
</div>
<div>
{reg_table()}
<div class="card2" style="margin-top:18px">
<h3 style="margin-top:0">Tender &amp; EPC prequalification</h3>
<p class="meta">PWD Class “A” (Unlimited Value) · NSIC/MUM-AD/GP/RS/S-108MH · MSME MH27A0057241 · PF &amp; ESIC compliant · ₹1 crore solvency.</p>
<p style="margin:12px 0 0"><a class="btn btn-red" href="#contact" data-svc="Maharashtra turnkey / tender enquiry">Discuss a Maharashtra project</a> <a class="btn btn-line" style="color:var(--acc)" href="profile{EXT}">Company profile</a></p>
</div>
</div></div>""")
        + f'<section class="band" style="padding-top:0"><div class="wrap" style="max-width:820px"><h2>Maharashtra turnkey &amp; tender FAQs</h2>{faq_html(MH_FAQ)}</div></section>'
    )

MH_TITLE = "A-Class Electrical Contractor in Maharashtra | Turnkey HT/LT & 33 kV | Safeline Electricals"
MH_META = "PWD Class A (Unlimited Value) & Govt. A-Class electrical contractor in Maharashtra (MC-11434, est. 1997). Turnkey 33 kV substations, overhead lines, MSEDCL & CEI approvals across Pune, Nashik, Aurangabad, Nagpur, Kolhapur & MMR."
MH_LD = [
    {"@type": "Service", "name": "Turnkey Electrical Contracting Services Across Maharashtra", "serviceType": "PWD Class A & Govt. A-Class Turnkey HT/LT Contracting",
     "description": MH_META, "provider": {"@id": SITE + "#business"},
     "areaServed": ["Maharashtra", "Pune", "Nashik", "Chhatrapati Sambhajinagar", "Aurangabad", "Nagpur", "Kolhapur", "Mumbai", "Navi Mumbai", "Thane", "Raigad"],
     "url": SITE + "electrical-contractor-in-maharashtra.php"},
    faq_ld(MH_FAQ),
]
W("electrical-contractor-in-maharashtra", simple_page("electrical-contractor-in-maharashtra", MH_TITLE, MH_META,
  "Govt. A-Class Electrical Contractor Across Maharashtra",
  "PWD Class 'A' (Unlimited Value) & NSIC-registered contractor executing turnkey 33 kV substations, HT/LT infrastructure and PSU projects across Pune, Nashik, Aurangabad, Nagpur, Kolhapur & MMR.",
  maharashtra_body(), crumb="Maharashtra Electrical Contractor", ld_extra=MH_LD))
W("profile", simple_page("profile", f"About Safeline Electricals – Electrical Contractor in Navi Mumbai since 1997", f"Safeline Electricals: A-Class Government licensed electrical contractor in MIDC Taloja, Navi Mumbai, established 1997 by Harish Madavi. Electrical, mechanical and civil work for government, PSU and industry.",
  "About Safeline Electricals", "A-Class Government licensed electrical contractor, established in 1997 in MIDC Taloja, Navi Mumbai.", about_body(), crumb="About us"))
W("contact", simple_page("contact", f"Contact Safeline Electricals – Electrical Contractor, MIDC Taloja, Navi Mumbai", "Contact Safeline Electricals, MIDC Taloja, Navi Mumbai: call +91 93721 56520 or +91 81048 61607, WhatsApp, email safelineelectricals@gmail.com, or send an enquiry.",
  "Contact us", "Call, WhatsApp or email us, or send your requirement through the form below.", contact_body(), crumb="Contact"))
W("clients", simple_page("clients", "Our Clients – Government, PSU & Industry | Safeline Electricals, Navi Mumbai", "Clients of Safeline Electricals include Indian Oil, MIDC, SAIL, Central and Maharashtra State Warehousing Corporations, Asian Paints, Exide Industries and Deepak Fertilizers.",
  "Our clients", "Government bodies, PSUs and private industry across Navi Mumbai, Mumbai, Thane and Raigad.", clients_body(), crumb="Clients"))
W("statuary", simple_page("statuary", "Statutory Details & Registrations | Safeline Electricals", "Statutory details of Safeline Electricals: Government electrical contractor licence MC-11434 (A-Class), PWD Class A registration, MSME, Udyam and NSIC registration, PF & ESIC, bank solvency.",
  "Statutory details", "Licences and registrations of Safeline Electricals, for vendor registration and tenders.", statutory_body(), crumb="Statutory details", mid=("About us","profile")))
W("tools", simple_page("tools", "Tools & Plant | Safeline Electricals, Navi Mumbai", "List of tools, plant and testing equipment of Safeline Electricals: meggers, earth testers, crimping tools up to 400 sq mm, cable jacks, welding machines and a 13 m boom lift.",
  "Tools & plant", "Equipment our teams use for installation, testing and maintenance.", tools_body(), crumb="Tools & plant", mid=("About us","profile")))
W("product", simple_page("product", "Electrical Products We Supply | Safeline Electricals, Navi Mumbai", "Electrical products supplied by Safeline Electricals: street light and FLP fittings, RMUs, HT metering kiosks, transformers, L.T. panels, DG sets, HT/LT cables, poles and chemical earthing.",
  "Products we supply", "Electrical equipment and materials we supply, with or without installation.", product_body(), crumb="Products").replace("</style>", PRODUCT_CSS + "</style>", 1))
W("blog", simple_page("blog", "Guides for Electrical Projects in Maharashtra | Safeline Electricals", "Practical guides from Safeline Electricals: MSEDCL new connection and load sanction, choosing an HT or LT connection, and earthing testing for factories.",
  "Guides", "Practical guides for plant owners and engineers planning electrical work in Maharashtra.", blog_body(), crumb="Guides"))
for g in BUILD_GUIDES:
    _page = guide_page(g)
    if MODE == "deploy" and pub_dt(g) > NOW_IST:
        _page = ("<?php if (time() < %d) { http_response_code(404); "
                 "include __DIR__ . '/404.php'; exit; } ?>\n" % pub_ts(g)) + _page
    W(g["slug"], _page)
W("privacy-policy", simple_page("privacy-policy", "Privacy Policy | Safeline Electricals", "How Safeline Electricals collects, uses and protects personal information shared through this website, WhatsApp, phone and email.",
  "Privacy policy", "How we handle the information you share with us.", PRIVACY, contact=False, crumb="Privacy policy"))
_404_html = simple_page("404", "Page not found | Safeline Electricals", "The page you are looking for could not be found.", "Page not found", "Sorry, we couldn't find that page.", NOTFOUND, contact=False, crumb="Page not found", noindex=True)
if MODE == "deploy":
    _404_html = "<?php http_response_code(404); ?>\n" + _404_html
W("404", _404_html)
open(os.path.join(OUT, "careers" + EXT), "w", encoding="utf-8").write(polish(simple_page("careers",
    "Careers – Electrician Jobs in Navi Mumbai (Taloja MIDC) | Safeline Electricals",
    "Electrician jobs at Safeline Electricals, Taloja MIDC, Navi Mumbai. We hire ITI electricians for industrial electrical projects across Navi Mumbai, Thane and Raigad.",
    "Careers at Safeline Electricals", "We hire ITI electricians and site staff for industrial electrical projects across Navi Mumbai, Thane and Raigad.",
    CAREERS_BODY, extra_js=CAREERS_JS if OPEN_JOBS else "", contact=False, crumb="Careers")).replace("</style>", CAREERS_CSS + "</style>", 1).replace(f'<a href="careers{EXT}">Careers</a></nav>', f'<a href="careers{EXT}" aria-current="page">Careers</a></nav>', 1))
for j in JOBS:
    W(j["slug"], job_page(j).replace("</style>", CAREERS_CSS + "</style>", 1))

# Rent a Boom Lift landing pages (own design and form handler, see boomlift.py)
import boomlift
BOOMLIFT_PAGES = boomlift.build(OUT, EXT, MODE, PG, header=polish(tophead(False)))

if MODE == "deploy":
    import sitemaps
    urls = [SITE] + [SITE + s["slug"] + ".php" for s in S] + [SITE + x + ".php" for x in EXTRA_PAGES] + [SITE + x + ".php" for x in BOOMLIFT_PAGES]
    sitemaps.write(OUT, SITE, urls, {SITE + g["slug"] + ".php": pub_dt(g) for g in ALL_GUIDES}, NOW_IST)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"# Safeline Electricals - search engines may crawl the whole site\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\nSitemap: {SITE}sitemap.php\n")
    allr = dict(REDIRECTS); allr.update(PG.OLD_REDIRECTS)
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
        "<Files \"turnstile-secret.php\">\n  Require all denied\n</Files>\n\n"
        "RewriteEngine On\n\n"
        + rules
        + "\n# Force https and non-www in a SINGLE hop\n"
        "RewriteCond %{HTTPS} off [OR]\n"
        "RewriteCond %{HTTP_HOST} ^www\\. [NC]\n"
        "RewriteRule ^(.*)$ https://safelineelectricals.com/$1 [R=301,L]\n"
    )
    shutil.copy(os.path.join(os.path.dirname(__file__), "send.php"), OUT)
    shutil.copy(os.path.join(os.path.dirname(__file__), "notify-deploy.php"), OUT)
print(MODE, sorted(os.listdir(OUT)))
