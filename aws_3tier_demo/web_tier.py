from flask import Flask
import requests
import os

app = Flask(__name__)
APP_TIER_URL = os.environ.get("APP_TIER_URL", "http://app:5000")

@app.route('/')
def home():
    try:
        response = requests.get(f"{APP_TIER_URL}/")
        return f"<h1>Web Tier</h1><p>Forwarded Response: {response.text}</p>"
    except Exception as e:
        return f"Error connecting to App Tier: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
