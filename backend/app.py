from flask import Flask, request, jsonify
from flask_cors import CORS
from summarizer import summarize_text
from dotenv import load_dotenv
import json
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

HISTORY_FILE = "history.json"


# -----------------------------
# Ensure history file exists
# -----------------------------
if not os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, "w") as f:
        json.dump([], f)


# -----------------------------
# Save summary history
# -----------------------------
def save_history(text, summary):

    entry = {
        "text_preview": text[:200],
        "summary": summary
    }

    try:
        with open(HISTORY_FILE, "r") as f:
            history = json.load(f)
    except Exception:
        history = []

    history.append(entry)

    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)


# -----------------------------
# Summarize API
# -----------------------------
@app.route("/summarize", methods=["POST"])
def summarize():

    try:

        data = request.get_json()

        if data is None:
            return jsonify({
                "status": "error",
                "message": "Invalid JSON request"
            }), 400

        text = data.get("text")
        length = data.get("length", "medium")

        if not text or len(text.strip()) == 0:
            return jsonify({
                "status": "error",
                "message": "Text input is required"
            }), 400

        summary = summarize_text(text, length)

        save_history(text, summary)

        return jsonify({
            "status": "success",
            "summary": summary
        })

    except Exception as e:

        print("❌ Backend Error:", str(e))

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# -----------------------------
# History API
# -----------------------------
@app.route("/history", methods=["GET"])
def history():

    try:

        with open(HISTORY_FILE, "r") as f:
            data = json.load(f)

        return jsonify(data)

    except Exception as e:

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


# -----------------------------
# Health Check API
# -----------------------------
@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "message": "Texer AI Summarizer API is running",
        "status": "ok"
    })


# -----------------------------
# Run Server
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
