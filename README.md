# Safeline Electricals – website

Redesign of [safelineelectricals.com](https://safelineelectricals.com) – A-Class Govt. licensed HT/LT electrical contractor, MIDC Taloja, Navi Mumbai (est. 1997).

## What's here

| Folder | What it is |
|---|---|
| `site/` | **Ready to upload.** Homepage, services overview, 18 service pages, About / Contact / Clients / Statutory / Tools / Products pages, 3 guides, privacy policy, 404 page, load calculator, careers, `send.php` (form mailer), `.htaccess` redirects, `sitemap.xml`, `robots.txt`, images. |
| `src/` | Source: `services.py` (all service page content), `pages.py` (company pages, guides, settings, old-URL redirects), `build.py` (generator), `src_index.html` (homepage template + styles), `send.php`, `img/`. |

Pages keep the **same `.php` URLs** as the old site so existing Google rankings carry over.

## Edit & rebuild

```bash
cd src
python3 build.py deploy    # writes ../site  (.php files, for hosting)
python3 build.py preview   # writes ../preview (.html files, for local viewing)
```

- Service page text, titles, meta descriptions, FAQs → `src/services.py`
- Homepage layout, styles, contact details → `src/src_index.html`
- Photos → `src/img/photos/*.webp` (current ones are free Unsplash stock, marked "Representative image" – replace with real project photos)

## Deploy

1. Back up the current site on the server.
2. Upload everything in `site/` (including the hidden `.htaccess`) to the web root. It overwrites `index.php`, the service pages and `careers.php`.
3. Send a test enquiry from the form – check it reaches safelineelectricals@gmail.com (check spam).
4. Submit `https://safelineelectricals.com/sitemap.xml` in Google Search Console.

## Settings (`src/pages.py`)

- `GTM_ID` – Google Tag Manager container. Set to the live site's existing `GTM-PLWTPGRV`; set `""` to switch tracking off.
- `GSC_VERIFY` – Google Search Console HTML-tag verification code, if you verify that way.
- The site pushes these events to the dataLayer: `contact_call`, `contact_whatsapp`, `contact_email`, `generate_lead` (form sent, with `service`) and `calculator_estimate` (with `kva`). In Tag Manager, add a GA4 event tag for each with a Custom Event trigger of the same name.

## SEO notes

- Every page has a self-referencing canonical (the old pages all pointed to the homepage).
- `.htaccess` 301-redirects (exact-match `RedirectMatch`) every old URL that has no page of its own – duplicates like `amc-electrical.php` and `cabal-tray.php`, the ~30 keyword pages listed on `links.php`, `chart.php`, `certificates.php` and the two old blog posts – to the closest new page, and serves `404.php` for missing pages.
- After the new site is live and the redirects work, the old redirected `.php` files can be deleted from the server.
- LocalBusiness, Service, Breadcrumb and FAQ schema on every page.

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
