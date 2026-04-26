"""Python backend: Flask app with JSON API and static frontend files."""

from __future__ import annotations

import json
import webbrowser
from http import HTTPStatus
from pathlib import Path

from flask import Flask, abort, jsonify, request, send_from_directory

HOST = "127.0.0.1"
PORT = 8765

_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = _ROOT / "frontend"

app = Flask(__name__)


def handle_submit(body: bytes) -> tuple[int, dict[str, object]]:
    try:
        data = json.loads(body.decode("utf-8"))
    except (json.JSONDecodeError, UnicodeError):
        return HTTPStatus.BAD_REQUEST, {"ok": False, "error": "Invalid JSON body."}

    if not isinstance(data, dict):
        return HTTPStatus.BAD_REQUEST, {"ok": False, "error": "Expected a JSON object."}

    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip()
    missing = []
    if not name:
        missing.append("Name")
    if not email:
        missing.append("Email")
    if missing:
        return HTTPStatus.UNPROCESSABLE_ENTITY, {
            "ok": False,
            "error": "Please fill in: " + ", ".join(missing) + ".",
        }

    display = f"Name: {name}\nEmail: {email}"
    return HTTPStatus.OK, {"ok": True, "display": display, "name": name, "email": email}


@app.post("/api/submit")
def api_submit() -> tuple:
    status, payload = handle_submit(request.get_data(cache=True))
    return jsonify(payload), status


@app.get("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.get("/<path:filename>")
def frontend_static(filename: str):
    if ".." in Path(filename).parts:
        abort(HTTPStatus.NOT_FOUND)
    return send_from_directory(FRONTEND_DIR, filename)


def main() -> None:
    if not FRONTEND_DIR.is_dir():
        raise SystemExit(f"Frontend directory not found: {FRONTEND_DIR}")

    url = f"http://{HOST}:{PORT}/"
    print(f"Flask: frontend + API at {url} (Ctrl+C to stop).")
    webbrowser.open(url)
    app.run(host=HOST, port=PORT, debug=False, use_reloader=False)


if __name__ == "__main__":
    main()
