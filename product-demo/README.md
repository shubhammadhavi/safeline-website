# Safeline Products local demo

This preview is isolated from the public site generator. It uses the local /product.php and /product.html routes. No live enquiries, payments or deployments are enabled.

From a fresh checkout, use the repository's Python environment and run these commands at the repository root.

```sh
python3 src/build.py preview
python3 product-demo/check.py
python3 product-demo/serve.py --open
```

Open http://127.0.0.1:8765/product.php. On macOS you can also double-click Start.command. Stop the server with Control+C. The catalogue can run with the Python standard library and src/img alone. Generate preview first for working links to the rest of the site.

Run `python3 product-demo/serve.py --static` to generate product-demo/product.html locally. The generated copy is excluded from Git. The direct-open catalogue embeds all product images, data, scripts and styles. Site navigation and related service links use the repository's existing preview directory. The page template uses the shared styles, header, catalogue layout and footer from GitHub main site/product.php (blob 7b57cec). The server reads the preview directory for images and navigation targets. Archivo and Inter use the same Google Fonts stylesheet as the website, with local fallback fonts when offline. No PHP interpreter is required. Run python3 -B serve.py --static from this folder after changing the template, data, scripts or styles.

The product catalogue simulates submission in memory. The basket and recent products use session storage. Selected files are held only while the page is open. Reloading drops attachments and contact details. The server has no submission handler. Demo pages are excluded from indexing.

## Asset and data notes

The unbranded product illustrations in images/ were generated for this demo. They are representative and should be replaced by approved model photography and checked against manufacturer data sheets before any production launch. The demo features 32 listings. Minimum quantities are illustrative project sizes, not approved sales terms or a guarantee of any order value. Specifications and ratings are sample enquiry choices. The overhead line and cable tray entries use the existing linemen and cable tray site photographs. The company logo and service descriptions come from the existing site. The repository README identifies the context photos in img/photos/*.webp as free Unsplash stock (https://unsplash.com/license). No paid stock folder images were selected for the product page.
