from rendering import asset, render

# Free calculators: power factor savings, and "HT or LT connection?" quick check.
# Placeholders like {u:slug} / {x} are filled by build.py.

# Price of an APFC panel per kVAr, in rupees, used for cost and payback.
# Leave None until Safeline confirms a figure: the tool then shows "ask for a quote" instead of a payback period.
APFC_PRICE_PER_KVAR = None

CALC_HUB = [
    (
        "power-factor-calculator",
        "Power factor savings",
        "Estimate monthly savings and the APFC panel size needed to improve your power factor.",
        "Your electricity bill",
        "bolt",
    ),
    (
        "ht-lt-connection-check",
        "HT or LT connection?",
        "Check the likely supply voltage, equipment and documents for your MSEDCL connection.",
        "Load in kVA and site location",
        "sub",
    ),
    (
        "load-calculator",
        "Load & transformer size",
        "Add your equipment to estimate connected load, maximum demand and transformer size.",
        "Equipment ratings and quantities",
        "panel",
    ),
]

PF_BODY = render("power-factor")

PF_JS = "<script>" + asset("pf.js") + "</script>"

HTLT_TIMELINES = ("Within 3 months", "3–6 months", "More than 6 months", "Just planning")
HTLT_BODY = render("htlt", timelines=HTLT_TIMELINES)

HTLT_JS = "<script>" + asset("htlt.js") + "</script>"

# Service pages that get a "Free tool" card in the sidebar: slug -> (tool slug, title, one line)
TOOL_CARDS = {
    "lt-panels-supplying-navi-mumbai": (
        "power-factor-calculator",
        "Power factor savings calculator",
        "See what a low power factor costs you and the APFC size that fixes it.",
    ),
    "amc-electrical-contractors-navi-mumbai": (
        "power-factor-calculator",
        "Power factor savings calculator",
        "See what a low power factor costs you and the APFC size that fixes it.",
    ),
    "msedcl-load-sanction-navi-mumbai": (
        "ht-lt-connection-check",
        "HT or LT connection?",
        "Find your likely supply voltage and what your site will need.",
    ),
    "liasoning-work-MSEDCL-PWD-navi-mumbai": (
        "ht-lt-connection-check",
        "HT or LT connection?",
        "Find your likely supply voltage and what your site will need.",
    ),
    "electrical-substation-installation-navi-mumbai": (
        "ht-lt-connection-check",
        "HT or LT connection?",
        "Find your likely supply voltage and what your site will need.",
    ),
    "transformer-installation-navi-mumbai": (
        "load-calculator",
        "Transformer size calculator",
        "Estimate your load and the transformer rating you need.",
    ),
}
