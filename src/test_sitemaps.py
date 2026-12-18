"""Exercise real deploy builds without touching the working site's files."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path


class SitemapTest(unittest.TestCase):
    def test_publication_and_edit(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "src"
            shutil.copytree(Path(__file__).parent, src)
            site = src.parent / "site"

            def run(day):
                clock = f"2026-12-{day}T23:00:00"
                subprocess.run(
                    [sys.executable, "-B", "build.py", "deploy"],
                    cwd=src,
                    env=dict(os.environ, BUILD_AT=clock),
                    check=True,
                    stdout=subprocess.DEVNULL,
                )
                rows = ET.parse(site / "sitemap.xml").getroot()
                dates = {row[0].text.split("/")[-1]: row[1].text for row in rows}
                self.assertEqual(len(rows), len(dates))
                if shutil.which("php"):
                    ist = timezone(timedelta(hours=5, minutes=30))
                    now = datetime(2026, 12, day, 23, tzinfo=ist)
                    php = (site / "sitemap.php").read_text()
                    frozen = php.replace("time()", str(int(now.timestamp())))
                    served = ET.fromstring(subprocess.check_output(["php"], input=frozen.encode()))
                    self.assertEqual(dates, {r[0].text.split("/")[-1]: r[1].text for r in served})
                return dates

            before = run(29)
            article = src / "guides/guide-test.md"
            article.write_text("""---
slug: guide-test
title: Scheduled guide
h1: Guide
meta: A scheduled guide
short: Guide listing
intro: Introduction
minutes: 2
publish_at: '2026-12-30 10:00'
sources: []
---
## Overview

See [services]({u:services}).
""")
            self.assertEqual(before, run(29))
            self.assertIn("guide-test.php", (site / "sitemap.php").read_text())
            after = run(30)
            self.assertEqual(
                after, {**before, **dict.fromkeys(["", "blog.php", "guide-test.php"], "2026-12-30")}
            )
            self.assertEqual(after, run(31))
            article.write_text(article.read_text().replace("Introduction", "New introduction"))
            self.assertEqual(run(31), {**after, "guide-test.php": "2026-12-31"})


if __name__ == "__main__":
    unittest.main()
