from pathlib import Path

from flask import Flask, send_from_directory

BASE_DIR = Path(__file__).resolve().parent

# This optional Flask server previews the same static files that Nginx serves
# in the EC2 deployment workflow. The production workflow deploys the static
# assets directly; it does not run this Flask process.
app = Flask(__name__, static_folder=None)


@app.after_request
def add_preview_security_headers(response):
    """Apply baseline browser security headers to every preview response."""
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault(
        "Referrer-Policy", "strict-origin-when-cross-origin"
    )
    response.headers.setdefault(
        "Permissions-Policy", "camera=(), geolocation=(), microphone=()"
    )
    return response


@app.get("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.get("/css/<path:filename>")
def css_assets(filename: str):
    return send_from_directory(BASE_DIR / "css", filename)


@app.get("/js/<path:filename>")
def js_assets(filename: str):
    return send_from_directory(BASE_DIR / "js", filename)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
