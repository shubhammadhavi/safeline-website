"""Read-only checks against public production URLs after FTP completes."""

import xml.etree.ElementTree as ET
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE = "https://safelineelectricals.com/"
for path in ("", "product.php", "blog.php", "contact.php", "sitemap.xml", "sitemap.php", "404.php"):
    request = Request(
        BASE + path, headers={"User-Agent": "SafelineReleaseCheck/1", "Cache-Control": "no-cache"}
    )
    try:
        with urlopen(request, timeout=20) as response:
            body = response.read()
            if path == "404.php" or response.url != BASE + path:
                raise ValueError(path)
            if path.startswith("sitemap"):
                if not len(ET.fromstring(body)):
                    raise ValueError(path)
            elif f'<link rel="canonical" href="{BASE}{path}">'.encode() not in body:
                raise ValueError(path)
    except HTTPError as exc:
        if path != "404.php" or exc.code != 404:
            raise
