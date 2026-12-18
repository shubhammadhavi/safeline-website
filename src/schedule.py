from datetime import datetime

import pages as PG
from settings import IST, MODE, NOW_IST


def pub_dt(g):
    """When a guide goes live, IST. publish_at='YYYY-MM-DD HH:MM' wins; else publish_date at 00:00."""
    sdt = g.get("publish_at") or (g.get("publish_date", "2026-12-01") + " 00:00")
    return datetime.strptime(sdt, "%Y-%m-%d %H:%M").replace(tzinfo=IST)


def pub_ts(g):
    return int(pub_dt(g).timestamp())


# Newest first; ties broken by position in PG.GUIDES so the order is stable.
ALL_GUIDES = [
    g
    for _, g in sorted(
        ((i, g) for i, g in enumerate(PG.GUIDES)), key=lambda x: (pub_dt(x[1]), x[0]), reverse=True
    )
]
PUB_GUIDES = [g for g in ALL_GUIDES if pub_dt(g) <= NOW_IST]  # live at build time
FUTURE_GUIDES = [g for g in ALL_GUIDES if pub_dt(g) > NOW_IST]  # revealed later by PHP
# Deploy writes every guide page and lets PHP decide; preview shows only what is live now.
BUILD_GUIDES = ALL_GUIDES if MODE == "deploy" else PUB_GUIDES


def php_gate_card(g, html_):
    """Wrap a listing card so it only appears from its publish time."""
    if MODE != "deploy" or pub_dt(g) <= NOW_IST:
        return html_
    return "<?php if (time() >= %d) { ?>%s<?php } ?>" % (pub_ts(g), html_)
