"""Build only the static preview and serve it on this Mac."""

import argparse
import subprocess
import sys
import webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PreviewHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header(
            "Content-Security-Policy",
            "connect-src 'none'; form-action 'none'; script-src 'self' 'unsafe-inline'",
        )
        super().end_headers()

    def list_directory(self, path):
        self.send_error(404)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--open", action="store_true")
    args = parser.parse_args()
    handler = partial(PreviewHandler, directory=str(ROOT / "preview"))
    with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        subprocess.run(
            [sys.executable, "src/build.py", "preview"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL
        )
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"Local preview  {url}\nPress Control-C to stop.", flush=True)
        if args.open:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
