"""Preview the static portfolio with its Vercel clean URLs and redirects."""

import argparse
import json
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit


ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
REDIRECTS = {rule["source"]: rule["destination"] for rule in CONFIG["redirects"]}


class PortfolioHandler(SimpleHTTPRequestHandler):
    def send_head(self):
        url = urlsplit(self.path)
        target = REDIRECTS.get(url.path)
        if (
            target is None
            and url.path != "/"
            and url.path.endswith("/")
            and not Path(super().translate_path(url.path)).is_dir()
        ):
            target = url.path.rstrip("/")
        if target is None and url.path.endswith(".html"):
            candidate = Path(super().translate_path(url.path))
            if candidate.is_file():
                target = url.path.removesuffix(".html")
        if target is not None:
            self.send_response(308)
            self.send_header("Location", urlunsplit(("", "", target, url.query, "")))
            self.send_header("Content-Length", "0")
            self.end_headers()
            return None
        return super().send_head()

    def translate_path(self, path):
        translated = super().translate_path(path)
        candidate = Path(translated + ".html")
        if not Path(translated).suffix and candidate.is_file():
            return str(candidate)
        return translated


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=4173)
    args = parser.parse_args()
    handler = partial(PortfolioHandler, directory=str(ROOT))
    with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        print(f"Portfolio preview: http://127.0.0.1:{args.port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
