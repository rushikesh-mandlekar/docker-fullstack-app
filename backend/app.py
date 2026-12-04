from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

DATA_FILE = "submissions.json"

@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "Flask backend is running"}), 200

@app.route("/api/submit", methods=["POST"])
def submit_form():
    data = request.get_json(silent=True) or request.form
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    message = data.get("message", "").strip()

    if not name or not email or not message:
        return jsonify({"error": "All fields (name, email, message) are required"}), 400

    # Process the submitted data
    processed_entry = {
        "name": name.title(),
        "email": email.lower(),
        "message": message,
        "submitted_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    # Save processed data to submissions.json
    records = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            records = json.load(f)
    records.append(processed_entry)
    with open(DATA_FILE, "w") as f:
        json.dump(records, f, indent=2)

    print("Processed submission:", processed_entry)
    return jsonify({
        "message": f"Thank you, {processed_entry['name']}! Your form was processed by Flask.",
        "data": processed_entry
    }), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
