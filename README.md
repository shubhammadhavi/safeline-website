# Safeline Electricals – website

Redesign of [safelineelectricals.com](https://safelineelectricals.com) – A-Class Govt. licensed HT/LT electrical contractor, MIDC Taloja, Navi Mumbai (est. 1997).

## What's here

| Folder | What it is |
|---|---|
| `site/` | **Ready to upload.** Homepage, services overview, 18 service pages, load calculator, careers, `send.php` (form mailer), `.htaccess` redirects, `sitemap.xml`, `robots.txt`, images. |
| `src/` | Source: `services.py` (all service page content), `build.py` (generator), `src_index.html` (homepage template + styles), `send.php`, `img/`. |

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

## SEO notes

- Every page has a self-referencing canonical (the old pages all pointed to the homepage).
- `.htaccess` 301-redirects old duplicate URLs (`amc-electrical.php`, `cabal-tray.php`, …) to the pages that should rank.
- LocalBusiness, Service, Breadcrumb and FAQ schema on every page.

## To do (needs input)

- [ ] Real project photos + scope → Projects / case studies page
- [ ] Google reviews on the site
- [ ] Mechanical / civil work and any extra services (APFC panels, bill audits, solar …)
- [ ] Licence & registration copies → downloads section
- [ ] Confirm projects count and team size
