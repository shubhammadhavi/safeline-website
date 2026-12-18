import os
from datetime import datetime, timedelta, timezone
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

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
HOME_TITLE = "Top A-Class Electrical Contractor in Mumbai & Navi Mumbai | Safeline Electricals"
HOME_H1 = "Top A-Class Electrical Contractor in Mumbai & Navi Mumbai"
HOME_META = "Safeline Electricals is a top A-Class Government licensed electrical contractor in Mumbai & Navi Mumbai (est. 1997). HT/LT works up to 33 kV, substations, MSEDCL & PWD liaisoning, LT panels and electrical AMC."

# Cloudflare Turnstile (free captcha) site key for the enquiry form. Leave "" and the
# form behaves exactly as before. The matching SECRET key does NOT belong in this repo –
# put it in turnstile-secret.php on the server (see README).
TURNSTILE_SITE_KEY = "0x4AAAAAAG0gkh8R6BvEy9LP"

SITE = "https://safelineelectricals.com/"
IST = timezone(timedelta(hours=5, minutes=30))


class Settings(BaseModel):
    model_config = ConfigDict(validate_default=True, frozen=True)
    title: str = Field(default=HOME_TITLE, min_length=1)
    heading: str = Field(default=HOME_H1, min_length=1)
    description: str = Field(default=HOME_META, min_length=1)
    turnstile: str = Field(default=TURNSTILE_SITE_KEY, pattern=r"^[A-Za-z0-9_-]*$")
    gtm: str = Field(default=GTM_ID, pattern=r"^(GTM-[A-Z0-9]+)?$")
    ads: str = Field(default=ADS_ID, pattern=r"^(AW-[0-9]+)?$")
    mode: Literal["preview", "deploy"]
    site: Literal["https://safelineelectricals.com/"] = SITE
    conversion: Literal["pageview", "leads"] = ADS_CONVERSION_MODE
    now: datetime


clock = os.getenv("BUILD_AT")
config = Settings.model_validate(
    {
        "mode": os.getenv("SAFELINE_MODE", "preview"),
        "now": datetime.fromisoformat(clock).replace(tzinfo=IST) if clock else datetime.now(IST),
    }
)
MODE = config.mode
NOW_IST = config.now
EXT = ".php" if MODE == "deploy" else ".html"
HOME = "/" if MODE == "deploy" else "index.html"
TODAY_IST = NOW_IST.strftime("%Y-%m-%d")
