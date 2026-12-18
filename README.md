# Safeline Electricals – website

Redesign of [safelineelectricals.com](https://safelineelectricals.com) – A-Class Govt. licensed HT/LT electrical contractor, MIDC Taloja, Navi Mumbai (est. 1997).

## What's here

| Folder | What it is |
|---|---|
| `site/` | **Ready to upload.** Homepage, services overview, 18 service pages, About / Contact / Clients / Statutory / Tools / Products pages, 3 guides, privacy policy, 404 page, load calculator, careers, `send.php` (form mailer), `.htaccess` redirects, `sitemap.xml`, `robots.txt`, images. |
| `src/` | Source: `services.py` (all service page content), `calcs.py` (power factor and HT/LT calculators; set `APFC_PRICE_PER_KVAR` to show cost and payback), `pages.py` (company pages, guides, settings, old-URL redirects), `build.py` (generator), `src_index.html` (homepage template + styles), `send.php`, `img/`. |

Pages keep the **same `.php` URLs** as the old site so existing Google rankings carry over.

## Edit & rebuild

```bash
cd src
python3 build.py deploy    # writes ../site  (.php files, for hosting)
python3 build.py preview   # writes ../preview (.html files, for local viewing)
```

- Service page text, titles, meta descriptions, FAQs → `src/services.py`
- Homepage layout, styles, contact details → `src/src_index.html`
- Photos → `src/img/photos/stock/` (licensed Adobe Stock from the Safeline Drive folder; the editorial-use-only file is deliberately not used) and `src/img/photos/*.webp` (free Unsplash stock, marked "Representative image" – replace with real project photos)

Commit `src/sitemap-dates.json` with content changes after running the deploy
build. Fresh scheduled checkouts use it to remember the first build date of
each revision (IST). It lives outside the uploaded folder. The initial dates
preserve the previous sitemap values, preferring guide publication dates
from the PHP sitemap. They are not independently verified historical dates.
Run `python3 src/test_sitemaps.py` from the repository root to test both
outputs (PHP execution requires the PHP CLI).

## Deploy

1. Back up the current site on the server.
2. Upload everything in `site/` (including the hidden `.htaccess`) to the web root. It overwrites `index.php`, the service pages and `careers.php`.
3. Send a test enquiry from the form – check it reaches safelineelectricals@gmail.com (check spam).
4. Submit `https://safelineelectricals.com/sitemap.xml` in Google Search Console.

## Enquiry form – spam and abuse controls (`src/send.php`)

The form mailer applies these, in order. Anything rejected gets a normal
"sent" response, so a bot never learns it was filtered.

| Check | What it does |
|---|---|
| Honeypot | Hidden `website` field. Filled in → dropped. |
| Time trap | The form reports how long it was on screen. Under `MIN_FILL_SECONDS` (3) → dropped. |
| Rate limit | More than `MAX_PER_IP_HOUR` (6) well-formed submissions from one IP in an hour → dropped. |
| Turnstile | Cloudflare captcha, verified server-side. Off until a secret key is installed (below). |
| Pitch score | Links, non-Indian mobile numbers and sales phrases score points. Score ≥ 2 → **delivered with `[SPAM?]` in the subject** and no `Reply-To`, so a Gmail filter can file it away. Nothing is thrown away. |

Every enquiry email now also carries the sender's IP, browser, captcha result and
how long the form took to fill in.

### Turning on Turnstile (free, invisible)

1. Cloudflare dashboard → **Turnstile** → Add widget. Hostname `safelineelectricals.com`, mode **Managed**. The domain does not need to use Cloudflare DNS.
2. Put the **site key** in `src/pages.py` → `TURNSTILE_SITE_KEY`, commit and push.
3. In Hostinger File Manager, create `public_html/turnstile-secret.php` containing the **secret key**:

   ```php
   <?php define('TURNSTILE_SECRET', '0x4AAA...');
   ```

   Keep it off GitHub — the repo is public. The FTP deploy only overwrites files it
   uploaded, so this one survives each deploy, and `.htaccess` blocks it from being served.
4. Send a test enquiry and check the email says `Captcha: pass`.

With no secret key installed the captcha is skipped and the form behaves exactly as
before. A failed captcha is tagged `[SPAM?]` rather than blocked, so a real customer is
never turned away — set `TURNSTILE_STRICT = true` in `send.php` to block instead.

### Gmail filter for the tagged ones

In Gmail → Search options → Subject `[SPAM?]` → Create filter → Apply label
"Enquiries – pitches". Leave *Skip the Inbox* off for the first week or two, so any
genuine enquiry caught by the score is still seen; tick it once the tagging looks
right. Do **not** use *Report spam* on these: they arrive
from `no-reply@safelineelectricals.com`, so Gmail would start junking real enquiry
notifications too.

## Settings (`src/pages.py`)

- `GTM_ID` – Google Tag Manager container. Set to the live site's existing `GTM-PLWTPGRV`; set `""` to switch tracking off.
- `GSC_VERIFY` – Google Search Console HTML-tag verification code, if you verify that way.
- `ADS_ID` / `ADS_CONVERSION` – the Google Ads tag the live site already uses. `ADS_CONVERSION_MODE = "pageview"` copies the old site (a "Purchase" conversion on every page load); set it to `"leads"` to fire the conversion only on form sends, phone clicks and WhatsApp clicks – agree this with whoever runs Google Ads first.
- `HOME_TITLE` / `HOME_H1` / `HOME_META` – the homepage keeps the live site's wording.
- The site pushes these events to the dataLayer: `contact_call`, `contact_whatsapp`, `contact_email`, `generate_lead` (form sent, with `service`) and `calculator_estimate` (with `kva`). In Tag Manager, add a GA4 event tag for each with a Custom Event trigger of the same name.

## SEO notes

- Every page has a self-referencing canonical (the old pages all pointed to the homepage).
- `.htaccess` 301-redirects (exact-match `RedirectMatch`) every old URL that has no page of its own – duplicates like `amc-electrical.php` and `cabal-tray.php`, the ~30 keyword pages listed on `links.php`, `chart.php`, `certificates.php` and the two old blog posts – to the closest new page, and serves `404.php` for missing pages.
- After the new site is live and the redirects work, the old redirected `.php` files can be deleted from the server.
- LocalBusiness, Service, Breadcrumb and FAQ schema on every page.

## Go-live checklist – protecting current Google rankings

On 19 Nov 2026 the old site ranked #1–#6 (non-branded Google search) for: electrical AMC contractor navi mumbai (#1), liasoning work MSEDCL navi mumbai (#1), transformer installation maintenance navi mumbai (#1), substation installation navi mumbai (#2), earthing system installation navi mumbai (#3), boom lift rental navi mumbai (#5), high mast lighting installation navi mumbai (#6, via the street light page).

What the new site keeps for those pages: the **same URL**, the **same title tag and H1** (checked word for word against the live site), equal or more body text, and the same internal links from every page. Changes that should help: each page now has a self-referencing canonical (the old `header.php` pointed every page's canonical at the homepage), structured data, and the sitemap lists every page.

Before upload
1. In Search Console → Performance → Pages, note every URL with clicks or impressions. Any URL redirected in `.htaccess` that gets real traffic should be checked before going live.
2. Take a full backup of `public_html` in Hostinger (so the old site can be restored in minutes).
3. Record today's positions for the keywords above.

After upload
4. Open each ranking page and a few redirected old URLs (e.g. `/amc-electrical.php`, `/earthing-pit-installation-in-thane.php`) and confirm they land correctly; check a missing URL shows the 404 page.
5. Search Console: submit `sitemap.xml`; use URL Inspection → Request indexing for the homepage and the seven ranking pages.
6. Re-check the keyword positions weekly for 4 weeks. Small movement in the first 1–3 weeks is normal while Google re-crawls; a drop of several places that lasts beyond that needs looking at.
7. Leave the old redirected `.php` files on the server for now; delete them after a few weeks once Search Console shows the redirects being followed.
8. Fix the Google Business Profile website link (it pointed to a dead .in domain) so it points to https://safelineelectricals.com/.

## To do (needs input)

- [ ] Real project photos + scope → Projects / case studies page
- [ ] Google reviews on the site
- [ ] Mechanical / civil work and any extra services (APFC panels, bill audits, solar …)
- [ ] Licence & registration copies → downloads section
- [ ] **Confirm PWD Class A registration was renewed** (certificate on old site valid 17-09-2019 to 16-09-2024) – if not, remove the PWD claims
- [ ] ISO 9001:2015 certificate on old site expired 11-03-2023 – not claimed on the new site; add back only if renewed
- [ ] Check the three guides with Harish Madavi before publishing
- [ ] Set up GA4 tags in Tag Manager for the events above; verify the site in Google Search Console and submit the sitemap
- [ ] Confirm projects count and team size
