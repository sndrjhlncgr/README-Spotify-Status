from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlencode, urlparse
import base64
import json
import urllib.error
import urllib.request


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        redirect_query = {}

        if "code" in query:
            redirect_query["code"] = query["code"][0]
        if "error" in query:
            redirect_query["error"] = query["error"][0]

        location = "/"
        if redirect_query:
            location = f"/?{urlencode(redirect_query)}"

        self.send_response(302)
        self.send_header("Location", location)
        self.end_headers()

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(content_length).decode("utf-8")

        try:
            payload = json.loads(raw_body)
            code = payload.get("code", "").strip()
            client_id = payload.get("client_id", "").strip()
            client_secret = payload.get("client_secret", "").strip()
            redirect_uri = payload.get("redirect_uri", "").strip()

            if not all([code, client_id, client_secret, redirect_uri]):
                self._send_json(400, {"error": "Missing required OAuth fields."})
                return

            credentials = f"{client_id}:{client_secret}".encode("utf-8")
            basic_auth = base64.b64encode(credentials).decode("utf-8")

            form_data = urlencode({
                "grant_type": "authorization_code",
                "code": code,
                "redirect_uri": redirect_uri,
            }).encode("utf-8")

            req = urllib.request.Request(
                "https://accounts.spotify.com/api/token",
                data=form_data,
                headers={
                    "Authorization": f"Basic {basic_auth}",
                    "Content-Type": "application/x-www-form-urlencoded",
                },
                method="POST",
            )

            with urllib.request.urlopen(req, timeout=15) as resp:
                token_data = json.loads(resp.read().decode("utf-8"))
                self._send_json(200, token_data)

        except urllib.error.HTTPError as exc:
            error_body = exc.read().decode("utf-8")
            try:
                parsed_error = json.loads(error_body)
            except json.JSONDecodeError:
                parsed_error = {"error": error_body}
            self._send_json(exc.code, parsed_error)
        except Exception as exc:
            self._send_json(500, {"error": str(exc)})

    def _send_json(self, status_code, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
