import json
from html import escape as esc

import settings
from rendering import asset, render
from settings import MODE, SITE

BIZ = {
    "@type": "Electrician",
    "@id": SITE + "#business",
    "name": "Safeline Electricals",
    "url": SITE,
    "logo": SITE + "img/logo-header.png",
    "image": SITE + "img/logo-header.png",
    "telephone": "+91-9372156520",
    "email": "safelineelectricals@gmail.com",
    "foundingDate": "1997-02",
    "founder": {"@type": "Person", "name": "Harish Madavi"},
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Plot No. ISP-10, Above Hotel Jaimatadi, Opp. Aditya Birla Company, MIDC Taloja Industrial Area",
        "addressLocality": "Navi Mumbai",
        "addressRegion": "Maharashtra",
        "postalCode": "410208",
        "addressCountry": "IN",
    },
    "geo": {"@type": "GeoCoordinates", "latitude": 19.0558691, "longitude": 73.1055177},
    "areaServed": ["Navi Mumbai", "Thane", "Raigad", "Mumbai"],
}

GSC = f'\n<meta name="google-site-verification" content="{settings.GSC_VERIFY}">' if settings.GSC_VERIFY else ""
GTM = (
    f"\n<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{settings.GTM_ID}');</script>"
    if settings.GTM_ID and MODE == "deploy"
    else ""
)
ADS = ""
if settings.ADS_ID and MODE == "deploy":
    ADS = (
        f'\n<script async src="https://www.googletagmanager.com/gtag/js?id={settings.ADS_ID}"></script>'
        f"\n<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{settings.ADS_ID}');"
        + (
            f"gtag('event','conversion',{{'send_to':'{settings.ADS_CONVERSION}','transaction_id':''}});"
            if settings.ADS_CONVERSION_MODE == "pageview"
            else ""
        )
        + "</script>"
    )


def head(title, meta, canon, ld, noindex=False):
    return render(
        "head",
        title=esc(title),
        meta=esc(meta),
        canon=canon,
        SITE=SITE,
        ADS=ADS,
        GSC=GSC,
        GTM=GTM,
        STYLE=asset("site.css"),
        SPRITE=render("sprite"),
        robots="noindex" if noindex else "index",
        schema=json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False),
    )
