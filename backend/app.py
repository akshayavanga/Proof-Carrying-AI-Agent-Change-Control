
from flask import Flask, request, jsonify, send_from_directory
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

agents = {}
audit_logs = []

def fingerprint(config):
    data = json.dumps(config, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()

def record_event(event):
    audit_logs.append({
        **event,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })

@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A valid JSON object is required"}), 400

    agent_id = data.get("agent_id")
    config = data.get("config")

    if not isinstance(agent_id, str) or not agent_id.strip():
        return jsonify({"error": "A valid agent_id is required"}), 400

    if not isinstance(config, dict):
        return jsonify({"error": "config must be a JSON object"}), 400

    agents[agent_id] = fingerprint(config)

    record_event({
        "event": "REGISTER",
        "agent_id": agent_id
    })

    return jsonify({
        "message": "Agent registered successfully",
        "agent_id": agent_id
    }), 201

@app.route("/verify", methods=["POST"])
def verify():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A valid JSON object is required"}), 400

    agent_id = data.get("agent_id")
    config = data.get("config")

    if not isinstance(agent_id, str) or not agent_id.strip():
        return jsonify({"error": "A valid agent_id is required"}), 400

    if not isinstance(config, dict):
        return jsonify({"error": "config must be a JSON object"}), 400

    current_hash = fingerprint(config)
    registered_hash = agents.get(agent_id)

    decision = (
        "ALLOW"
        if registered_hash is not None and registered_hash == current_hash
        else "BLOCK"
    )

    record_event({
        "event": "VERIFY",
        "agent_id": agent_id,
        "decision": decision
    })

    return jsonify({
        "agent_id": agent_id,
        "decision": decision,
        "fingerprint": current_hash
    })

@app.route("/audit", methods=["GET"])
def audit():
    return jsonify(audit_logs)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
