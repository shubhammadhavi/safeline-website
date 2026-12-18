"""Service-specific steps for the existing four-stage layout."""

from rendering import render

PROCESSES = {
    "maintenance": (
        "How an AMC works",
        [
            ("Equipment list", "Share your equipment ratings, maintenance records and shutdown windows."),
            ("Site review", "We review access, equipment condition and testing needs with your team."),
            ("Maintenance plan", "Agree on the visit schedule, scope, exclusions and breakdown support."),
            ("Visits and reports", "We record findings after each visit and flag repairs for your approval."),
        ],
    ),
    "rental": (
        "How to hire a boom lift",
        [
            ("Work details", "Tell us the working height, site location and dates."),
            ("Access check", "We check vehicle access, ground conditions and space for the outriggers."),
            ("Rental quote", "Confirm the shift hours, operator and transport charges."),
            (
                "Site visit",
                "Our operator brings the lift to the agreed location and checks the setup before work.",
            ),
        ],
    ),
    "approval": (
        "How we help with approvals",
        [
            ("Requirement", "Tell us the supply voltage, load and approval you need."),
            ("Document review", "We check the drawings and records and list any missing documents."),
            ("Application", "We help prepare the submission and respond to queries from the authority."),
            ("Follow-up", "We track the application and explain any inspection or further action required."),
        ],
    ),
    "supply": (
        "From specification to delivery",
        [
            ("Requirement", "Share the equipment ratings, quantities and site location."),
            ("Specification", "We check the specification against your drawings and existing equipment."),
            ("Quotation", "Confirm the price, delivery schedule and whether installation is included."),
            ("Delivery", "We coordinate delivery and any installation or testing included in the order."),
        ],
    ),
    "installation": (
        "How a project runs",
        [
            ("Enquiry", "Call, WhatsApp or send the form with your scope or BOQ."),
            ("Site survey", "Our engineer visits the site and confirms the technical requirement."),
            ("Quotation", "A detailed quotation with scope, materials and timeline."),
            ("Execution & handover", "Installation, testing, commissioning and approvals, then handover."),
        ],
    ),
}
BY_SERVICE = {
    "Electrical AMC": "maintenance",
    "Boom Lift Rental": "rental",
    "Liaisoning – MSEDCL & PWD": "approval",
    "MSEDCL Load Sanction": "approval",
    "Electrical Inspector Approval": "approval",
    "22/11 kV RMU": "supply",
    "Kiosk (HT Metering Unit)": "supply",
    "L.T. Panels": "supply",
    "DG Sets": "supply",
}


def process(name: str):
    title, steps = PROCESSES[BY_SERVICE.get(name, "installation")]
    return title, render("steps", steps=zip(("phone", "pin", "quote", "bolt"), steps, strict=True))
