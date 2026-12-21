import urllib.parse
from datetime import datetime

from components import esc, simple_page
from rendering import asset, render
from settings import EXT, SITE, TODAY_IST

# Careers: open positions + quick apply. Applications go to the HR WhatsApp number
# (95946 67999, careers only) or by email. Styles and script are used on careers only.
CAREERS_CSS = asset("careers.css")
CAREERS_JS = "\n<script>" + asset("careers.js") + "</script>"

# Job openings. One entry per job: the careers listing card, the job's own page
# (<slug>.php) and its JobPosting structured data are all built from this data.
# A job is shown while "open" is True and today (IST) is on or before
# "valid_through". To close a job early (filled), set "open": False. A closed job
# leaves the listing and the sitemap; its page stays up as "closed", noindex,
# with no JobPosting markup.
JOB_LOCATION = "Taloja MIDC, Navi Mumbai"
JOB_ADDRESS = {
    "@type": "PostalAddress",
    "streetAddress": "MIDC Taloja Industrial Area",
    "addressLocality": "Navi Mumbai",
    "addressRegion": "Maharashtra",
    "postalCode": "410208",
    "addressCountry": "IN",
}
JOBS = [
    {
        "slug": "electrical-supervisor-job-navi-mumbai",
        "title": "Electrical Supervisor",
        "open": True,
        "date_posted": "2026-12-15",
        "valid_through": "2027-03-15",
        "pay": (25000, 35000),
        "card": [
            ("Job timings", "9:30 AM – 6:30 PM, Mon – Sat"),
            ("Interviews", "11:00 AM – 4:00 PM, Mon – Sat"),
            ("Work", "Supervise site teams on industrial electrical projects"),
        ],
        "facts": [
            ("Experience", "Experienced candidates only – freshers are not considered"),
            ("Qualification", "ITI (minimum)"),
            ("Job timings", "9:30 AM – 6:30 PM, Mon – Sat"),
            ("Interviews", "11:00 AM – 4:00 PM, Mon – Sat"),
        ],
        "work": ["Supervise site teams on industrial electrical projects"],
        "who": ["Minimum qualification: ITI", "Experienced candidates only – freshers are not considered"],
        "hours": "9:30 AM – 6:30 PM, Mon – Sat",
        "months": None,
    },
    {
        "slug": "iti-electrician-job-navi-mumbai",
        "title": "ITI Electrician",
        "open": True,
        "date_posted": "2026-12-15",
        "valid_through": "2027-03-15",
        "pay": (20000, 30000),
        "card": [
            ("Experience", "1 – 2 years"),
            ("Eligibility", "10th pass + ITI Electrician. English not required."),
            ("Work", "Site installation, cabling, panel and maintenance work"),
        ],
        "facts": [
            ("Experience", "1 – 2 years"),
            ("Eligibility", "10th pass + ITI Electrician. English not required."),
        ],
        "work": ["Site installation, cabling, panel and maintenance work"],
        "who": ["10th pass + ITI Electrician", "1 – 2 years of experience", "English not required"],
        "hours": None,
        "months": 12,
    },
]


def job_open(j):
    return j["open"] and TODAY_IST <= j["valid_through"]


OPEN_JOBS = [j for j in JOBS if job_open(j)]


def inr(n):
    return f"₹{n:,}"


def job_pay(j):
    return f"{inr(j['pay'][0])} – {inr(j['pay'][1])}"


def nice_date(d):
    dt = datetime.strptime(d, "%Y-%m-%d")
    return f"{dt.day} {dt:%b %Y}"


def job_cards():
    if not OPEN_JOBS:
        return "<p>There are no open positions right now. You can still send us your CV.</p>"
    out = ['<div class="jobs">']
    for j in OPEN_JOBS:
        dl = "\n".join(f"    <dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in j["card"])
        out.append(
            render(
                "job-card",
                slug=j["slug"],
                ext=EXT,
                title=esc(j["title"]),
                location=JOB_LOCATION,
                pay=job_pay(j),
                deadline=dl,
            )
        )
    out.append(" </div>")
    return "\n".join(out)


def job_dialog(jobs):
    opts = "".join(f"<option>{esc(j['title'])}</option>" for j in jobs)
    return render("job-dialog", options=opts)


CAREERS_BODY = render(
    "careers",
    count=len(OPEN_JOBS),
    cards=job_cards(),
    dialog=job_dialog(OPEN_JOBS) if OPEN_JOBS else "",
)
COMPANY_PARA = "Safeline Electricals has carried out electrical, mechanical and civil work since 1997 for government bodies, PSUs and private industry across Navi Mumbai, Thane and Raigad. Our teams work on substations, HT and LT cabling, panels, earthing and maintenance at industrial sites."


def job_summary(j):
    return f"Safeline Electricals is hiring an {j['title']} for full-time, on-site work at {JOB_LOCATION}. Salary: {job_pay(j)} per month."


def job_sections(j):
    """Visible job description; the same HTML is used as the JobPosting description."""
    li = lambda xs: "<ul>" + "".join(f"<li>{esc(x)}</li>" for x in xs) + "</ul>"
    hours = f"<p>Job timings: {esc(j['hours'])}.</p>" if j["hours"] else ""
    return (
        f"<h2>About the job</h2><p>{esc(job_summary(j))}</p>{hours}"
        f"<h2>What you will do</h2>{li(j['work'])}"
        f"<h2>Who can apply</h2>{li(j['who'])}"
        f"<h2>About Safeline Electricals</h2><p>{esc(COMPANY_PARA)}</p>"
    )


def job_ld(j):
    ld = {
        "@type": "JobPosting",
        "title": j["title"],
        "description": job_sections(j),
        "datePosted": j["date_posted"],
        "validThrough": j["valid_through"],
        "employmentType": "FULL_TIME",
        "hiringOrganization": {
            "@type": "Organization",
            "name": "Safeline Electricals",
            "sameAs": SITE,
            "logo": SITE + "img/logo-header.png",
        },
        "jobLocation": {"@type": "Place", "address": JOB_ADDRESS},
        "baseSalary": {
            "@type": "MonetaryAmount",
            "currency": "INR",
            "value": {
                "@type": "QuantitativeValue",
                "minValue": j["pay"][0],
                "maxValue": j["pay"][1],
                "unitText": "MONTH",
            },
        },
        "educationRequirements": {
            "@type": "EducationalOccupationalCredential",
            "credentialCategory": "professional certificate",
        },
        "url": SITE + j["slug"] + ".php",
    }
    if j["hours"]:
        ld["workHours"] = j["hours"]
    if j["months"]:
        ld["experienceRequirements"] = {
            "@type": "OccupationalExperienceRequirements",
            "monthsOfExperience": j["months"],
        }
    return ld


def job_page(j):
    is_open = job_open(j)
    facts = [
        ("Job type", "Full-time · On-site"),
        ("Location", f"{JOB_LOCATION}, Maharashtra 410208"),
        ("Salary", f"{job_pay(j)} per month"),
    ] + j["facts"]
    dl = "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in facts)
    dates = (
        f'<p class="meta">Posted <time datetime="{j["date_posted"]}">{nice_date(j["date_posted"])}</time> · '
        f'Open until <time datetime="{j["valid_through"]}">{nice_date(j["valid_through"])}</time></p>'
    )
    wa = "https://wa.me/919594667999?text=" + urllib.parse.quote(
        f"Hello Safeline Electricals, I want to apply for the {j['title']} job. Name: , Qualification/ITI trade: , Experience: , Location: "
    )
    mail = "mailto:safelineelectricals@gmail.com?subject=" + urllib.parse.quote(
        f"Job application: {j['title']}"
    )
    if is_open:
        apply_main = (
            "<h2>How to apply</h2><p>Use <b>Quick apply</b> to fill a short form and send it to us on WhatsApp or by email, or message us on WhatsApp or email your CV directly. Send:</p>"
            "<ul><li>Your name and phone number</li><li>Qualification / ITI trade</li><li>Years of experience and type of work done</li><li>Where you currently live</li></ul>"
        )
        aside = (
            f'<aside><div class="card"><h3>Apply for this job</h3>'
            f'<button type="button" class="btn btn-red" data-apply="{esc(j["title"])}">Quick apply</button>'
            f'<a class="btn btn-line" href="{esc(wa)}" target="_blank" rel="noopener"><svg class="i"><use href="#i-wa"/></svg>Apply on WhatsApp</a>'
            f'<a class="btn btn-line" href="{esc(mail)}">Email your CV</a>'
            f'<p style="color:var(--mute);font-size:14px;margin:12px 0 0">safelineelectricals@gmail.com</p></div></aside>'
        )
        status = dates
    else:
        apply_main, aside = "", ""
        status = f'<p class="jclosed"><b>This position is closed.</b> See <a href="careers{EXT}">current openings</a>.</p>'
    body = (
        f'<section class="band"><div class="wrap sv-main">\n <article class="jobd">\n  {status}\n  <dl class="jfacts">{dl}</dl>\n  '
        f'{job_sections(j)}\n  {apply_main}\n  <p><a href="careers{EXT}">← All open positions</a></p>\n </article>\n {aside}\n</div></section>\n'
        + (job_dialog([j]) if is_open else "")
    )
    title = f"{j['title']} Job in Taloja MIDC, Navi Mumbai | Safeline Electricals"
    meta = f"{j['title']} job at Safeline Electricals, {JOB_LOCATION}. Full-time, on-site. Salary {job_pay(j)} per month. Apply on WhatsApp or by email."
    page = simple_page(
        j["slug"],
        title,
        meta,
        f"{j['title']} – {JOB_LOCATION}",
        job_summary(j),
        body,
        extra_js=CAREERS_JS if is_open else "",
        contact=False,
        crumb=j["title"],
        mid=("Careers", "careers"),
        ld_extra=[job_ld(j)] if is_open else None,
        noindex=not is_open,
    )
    return page
