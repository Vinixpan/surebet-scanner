import os, requests
from flask import Flask, jsonify, render_template
app = Flask(__name__)
API_KEY = os.getenv("ODDSPAPI_API_KEY", "")
BASE = "https://api.oddspapi.io/v4"

def api_get(path, params=None):
    if not API_KEY:
        raise RuntimeError("ODDSPAPI_API_KEY is not configured in Render.")
    headers = {"x-api-key": API_KEY}
    r = requests.get(f"{BASE}/{path.lstrip('/')}", headers=headers, params=params or {}, timeout=20)
    r.raise_for_status()
    return r.json()

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.get("/api/status")
def status():
    return jsonify({"configured": bool(API_KEY), "provider": "OddsPapi", "mode": "prematch"})

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/scan")
def scan():
    # API response schemas differ by OddsPapi plan/endpoint; surface raw data first.
    try:
        sports = api_get("sports")
        bookmakers = api_get("bookmakers")
        fixtures = api_get("fixtures", {"status": "prematch"})
        return jsonify({"sports": sports, "bookmakers": bookmakers, "fixtures": fixtures})
    except requests.HTTPError as e:
        return jsonify({"error": f"OddsPapi returned HTTP {e.response.status_code}", "details": e.response.text[:1000]}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "10000")))
