"""Check the local catalogue and its HTTP responses without opening a socket."""
import json
import re
import unittest
from io import BytesIO

from serve import Handler, categories, products


class Response(Handler):
    def __init__(self, path):
        self.path = path
        self.request_version = "HTTP/1.1"
        self.requestline = "GET " + path
        self.command = "GET"
        self.wfile = BytesIO()
        self.do_GET()
        self.headers, self.body = self.wfile.getvalue().split(b"\r\n\r\n", 1)

    def log_message(self, *args):
        pass


class CatalogueTest(unittest.TestCase):
    def page(self, path):
        response = Response("/" + path)
        self.assertIn(b"200 OK", response.headers, path)
        self.assertIn(b"connect-src 'none'", response.headers)
        self.assertIn(b"form-action 'none'", response.headers)
        self.assertIn(b"X-Robots-Tag: noindex", response.headers)
        self.assertTrue(response.body, path)
        return response.body

    def test_catalogue(self):
        html = self.page("product.php")
        self.assertEqual(html, self.page("product.html"))
        self.assertIn(b"<h1>Products</h1></div>", html)
        schema = re.search(r'application/ld\+json">(.+?)</script>', html.decode())
        self.assertEqual(len(json.loads(schema[1])["itemListElement"]), len(products))
        for asset in set(re.findall(r'(?:href|src)="([\w./-]+)"', html.decode())):
            self.page(asset)

    def test_items(self):
        self.assertGreaterEqual(len(products), 30)
        self.assertEqual(len({p["id"] for p in products}), len(products))
        self.assertEqual({p["c"] for p in products}, set(range(len(categories))))
        for p in products:
            with self.subTest(product=p["name"]):
                self.assertGreaterEqual(p["minimum"], 1)
                self.assertTrue(p["choices"] and p["unit"] and p["specs"])
                self.assertIn(p["name"].encode(), self.page(f'product.php?item={p["id"]}').split(b'</title>')[0])
                self.assertEqual(self.page(f'images/{p["id"]}.webp')[8:12], b'WEBP')
                self.page(p["service"][1] + ".html")
                if p["photo"]:
                    self.page(f'img/photos/{p["photo"]}.webp')

    def test_no_submission_routes(self):
        for path in ("/send.php", "/lift-quote.php", "/../site/send.php", "/serve.py"):
            self.assertIn(b"404", Response(path).headers)
        self.assertFalse(hasattr(Handler, "do_POST"))


if __name__ == "__main__":
    unittest.main()
