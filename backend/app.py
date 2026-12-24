
from flask import Flask, request, jsonify, send_from_directory
import hashlib
import json
from datetime import datetime

app = Flask(__name__, static_folder="../frontend")

agents = {}
audit_logs = []

def fingerprint(config):
    data = json.dumps(config, sort_keys=True)
    return hashlib.sha256(data.encode()).hexdigest()

@app.route("/")
def home():
    return send_from_directory("../frontend", "index.html")

@app.route("/register", methods=["POST"])
def register():
    data = request.json
    agent_id = data.get("agent_id")
    config = data.get("config")

    if not agent_id or not isinstance(config, dict):
        return jsonify({"error": "agent_id and config are required"}), 400

    agents[agent_id] = fingerprint(config)
    audit_logs.append({
        "event": "REGISTER",
        "agent_id": agent_id,
        "timestamp": datetime.utcnow().isoformat()
    })

    return jsonify({"message": "Agent registered successfully"})

@app.route("/verify", methods=["POST"])
def verify():
    data = request.json
    agent_id = data.get("agent_id")
    config = data.get("config")

    if not agent_id or not isinstance(config, dict):
        return jsonify({"error": "agent_id and config are required"}), 400

    current_hash = fingerprint(config)
    registered_hash = agents.get(agent_id)

    decision = "ALLOW" if registered_hash == current_hash else "BLOCK"

    audit_logs.append({
        "event": "VERIFY",
        "agent_id": agent_id,
        "decision": decision,
        "timestamp": datetime.utcnow().isoformat()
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
    app.run(debug=True)
