# Development and release guide

## Baseline

GitHub main and the isolated checkout both resolved to 969b41debce0266e91d8306662a5d36992d70680 on 18 December 2026, including Products and URL-specific sitemap dates. The live homepage title agreed with source. The public Products URL could not be inspected. This is a source build comparison, not proof of deployed bytes. Tracked site/ predates the active Turnstile configuration and has different guide cards. Do not upload that snapshot.

## Build flow

Run commands from the repository root in the environment from README. build.py selects preview or deploy before importing builder.py. Run each mode in a separate process. settings.py owns site, tracking, mode and IST clock. BUILD_AT accepts a local IST timestamp without offset for tests. Leave it unset for releases.

content.py validates guide front matter and service fields. pages.py and services.py contain company data and the service catalogue. schedule.py orders guides and generates PHP gates. components.py and seo.py supply shared HTML, metadata and structured data. landing.py, company.py, regions.py, careers.py, articles.py, calcs.py and boomlift.py assemble page families. Templates are in src/templates and CSS and JS in src/assets. The generator inlines assets to preserve existing markup and requests. Jinja uses strict variables with trusted markup. Escape new text in Python and review raw HTML. Some component strings, tracking snippets and final accessibility transformations remain in Python.

sitemaps.py fingerprints page content while excluding shared forms and automatic feeds. Keep src/sitemap-dates.json under source control. validation.py checks generated PHP pages, metadata, JSON-LD structure, internal file destinations, redirects, noindex and XML membership and dates. This does not crawl external URLs or execute Apache.

## Publish a guide

Copy one src/guides/*.md to a new unique filename matching its slug. Keep YAML between the two delimiter lines. Supply title, h1, meta, intro, short, minutes, sources (pairs of label and URL), and tag. Use a quoted publish_at such as '2027-01-08 13:00' in IST or publish_date such as '2027-01-08' for midnight. Set date to the display date. Omitted scheduling defaults to 1 December 2026 for the original articles. Order breaks ties. Optional cta accepts h2, p, svc and btn. The optional modified field supplies the Article dateModified value. Remove it on new articles to use the publication day.

Start every section with a level-two Markdown heading and a blank line. Use Markdown paragraphs and [links]({u:services}) or a raw HTML section beginning with a tag. Raw sections pass through unchanged. Use only trusted content and check links before release. Preview omits future guides. Deploy writes them with a PHP 404 gate and timed listing and sitemap entries. The static XML refreshes at build time.

Run both builds, inspect the page, listings and ledger changes, and commit the ledger alongside content. Historical comparisons use the original 72 filenames so adding a guide needs no baseline update. The release build validates the full current corpus. Changes to existing pages or templates still trigger the migration gates. For a later intentional change, review generated differences and advance the approved baseline, manifest and screenshot references together in a separate reviewed change. Never regenerate expected results to clear an unexplained failure.

## Checks

```sh
npm ci --ignore-scripts
npx playwright install chromium
ruff check src tests ops
npm run lint
python -m pytest -q
mkdir -p .baseline
git archive 969b41debce0266e91d8306662a5d36992d70680 src | tar -x -C .baseline
python tests/parity.py original
python tests/parity.py
python tests/calendar_parity.py
npm test
```

Use fresh disposable .baseline and .candidate folders. The original command patches only the copied clock. The manifest records every relative path and SHA-256 for both builds at 23:40 IST on 18 December 2026. Calendar comparisons cover the second before publication, publication time and expired jobs. PHP CLI enables the dynamic sitemap assertions. Browser checks compare same-browser PNGs at 1440, 820 and 390 pixels wide, block network requests, freeze slide rotation and the animated SVG emblem and exercise local preview interactions. Inspect test-results on mismatches. External fonts, live Turnstile, email delivery and analytics are outside this test.

## Releases and recovery

The workflow verifies pull requests and main, builds daily at 09:00 IST and accepts manual main runs. It requires FTP_SERVER, FTP_USERNAME, FTP_PASSWORD and DEPLOY_NOTIFY_TOKEN in GitHub secrets. Keep turnstile-secret.php only on Hostinger. Maintain a separate Hostinger backup including hidden files and server configuration. PHP, Apache rewrite rules and the existing FTP root are unchanged.

Verified builds retain a tar archive with .htaccess for 30 days. Production jobs serialize and confirm current main. The existing FTP action compares its remote state and uploads changes. Never enable a destructive clean or include server secrets. FTP is not atomic. After upload ops/smoke.py checks public pages, both sitemaps and the 404 with GET requests. A failed smoke check stops notification and requires investigation.

For rollback, open Build and Deploy to Hostinger on main and supply the numeric run ID of a successful normal main release in rollback_run. This restores the verified archive without rebuilding, even when current verification fails. Rollback runs have no new archive. Check the smoke result and verify pages in Hostinger. Revert the faulty source on main before the next scheduled run or pause scheduling during recovery. PHP gates use server time even for restored files. For expired artifacts or damaged FTP state, restore the Hostinger backup, preserve server secrets and reconcile the FTP state file before resuming sync.
