"""Lightweight localhost server for Neosys_Medicare.html."""

import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import webbrowser

ROOT = Path(__file__).resolve().parent


class PromotionHandler(SimpleHTTPRequestHandler):
    """Serve Neosys_Medicare.html as the root page with no-cache headers."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.path = "/Neosys_Medicare.html"
        super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()


def main():
    parser = argparse.ArgumentParser(description="Run Neosys Medicare site on localhost.")
    parser.add_argument("--port", type=int, default=8080, help="Port to listen on (default: 8080)")
    parser.add_argument("--open", action="store_true", help="Open the page in default browser")
    args = parser.parse_args()

    server = ThreadingHTTPServer(("127.0.0.1", args.port), PromotionHandler)
    url = f"http://localhost:{args.port}/"
    print(f"Serving Neosys Medicare at {url} (Ctrl+C to stop)", flush=True)
    if args.open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
