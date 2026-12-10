"""Small standard-library HTTP API for the job feed.

Run with ``python -m jobfeed.server`` and request
``GET /jobs?city=Pune&q=analyst``.
"""
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from .feed import load, search


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "jobs.json"


class JobsHandler(BaseHTTPRequestHandler):
    """Serve the fresher job search endpoint."""

    def do_GET(self):
        request = urlsplit(self.path)
        if request.path != "/jobs":
            self.send_error(HTTPStatus.NOT_FOUND, "Only /jobs is available")
            return

        params = parse_qs(request.query)
        jobs = search(
            load(DATA_PATH),
            city=params.get("city", [None])[0],
            role_contains=params.get("q", [None])[0],
        )
        body = json.dumps(jobs).encode("utf-8")
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        """Keep the development server quiet during scripted checks."""


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 8000), JobsHandler)
    print("Serving job feed at http://127.0.0.1:8000/jobs")
    server.serve_forever()


if __name__ == "__main__":
    main()
