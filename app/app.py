import random
import time

from flask import Flask, jsonify, render_template, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Fake user store — credentials travel in plaintext for Wireshark demo
USERS = {
    "admin": "password123",
    "alice": "hunter2",
    "bob": "qwerty",
}

# ---------- Auth ----------


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(force=True)
    username = data.get("username", "")
    password = data.get("password", "")

    if USERS.get(username) == password:
        return jsonify(
            {
                "status": "ok",
                "token": "tok_" + username + "_abc123",
                "message": "Login successful",
            }
        )
    return jsonify({"status": "error", "message": "Invalid credentials"}), 401


@app.route("/logout", methods=["POST"])
def logout():
    return jsonify({"status": "ok", "message": "Logged out"})


# ---------- REST API ----------

FAKE_USERS = [
    {
        "id": 1,
        "name": "Alice Johnson",
        "role": "admin",
        "email": "alice@corp.internal",
    },
    {
        "id": 2,
        "name": "Bob Smith",
        "role": "user",
        "email": "bob@corp.internal",
    },
    {
        "id": 3,
        "name": "Carol White",
        "role": "user",
        "email": "carol@corp.internal",
    },
    {
        "id": 4,
        "name": "Dave Brown",
        "role": "guest",
        "email": "dave@corp.internal",
    },
]


@app.route("/users", methods=["GET"])
def get_users():
    return jsonify({"status": "ok", "users": FAKE_USERS})


@app.route("/data", methods=["GET"])
def get_data():
    records = [
        {
            "id": i,
            "value": round(random.uniform(0, 100), 2),
            "label": "metric_" + str(i),
        }
        for i in range(1, 11)
    ]
    return jsonify(
        {"status": "ok", "timestamp": time.time(), "records": records}
    )


# ---------- Heartbeat / polling ----------


@app.route("/heartbeat", methods=["GET"])
def heartbeat():
    return jsonify(
        {
            "status": "alive",
            "uptime": round(time.time() % 86400, 1),
            "ts": time.time(),
        }
    )


# ---------- File upload ----------


@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"status": "error", "message": "No file part"}), 400
    f = request.files["file"]
    size = len(f.read())
    return jsonify(
        {
            "status": "ok",
            "filename": f.filename,
            "bytes_received": size,
            "message": "Upload complete",
        }
    )


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
