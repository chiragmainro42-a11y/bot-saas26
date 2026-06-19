from flask import Flask, request, jsonify, send_file
import json, os, uuid

app = Flask(__name__)

DB = "db.json"
CLIENT_FILE = "client.exe"   # uploaded exe

# ---------- DB ----------
def load():
    if not os.path.exists(DB):
        return {"users": {}, "bots": [], "orders": {}}
    return json.load(open(DB))

def save(d):
    json.dump(d, open(DB, "w"), indent=4)

# ---------- VERSION ----------
VERSION = "1.0"

@app.route("/version")
def version():
    return jsonify({"version": VERSION})

@app.route("/download_client")
def download_client():
    return send_file(CLIENT_FILE, as_attachment=True)

# ---------- LOGIN ----------
@app.route("/login", methods=["POST"])
def login():
    db = load()
    email = request.json["email"]

    if email not in db["users"]:
        db["users"][email] = {"bots": []}

    save(db)
    return jsonify({"status": "ok"})

# ---------- GET BOTS ----------
@app.route("/bots")
def bots():
    return jsonify(load()["bots"])

# ---------- ADD BOT ----------
@app.route("/add_bot", methods=["POST"])
def add_bot():
    db = load()
    d = request.json

    bot = {
        "id": str(uuid.uuid4()),
        "name": d["name"],
        "desc": d["desc"],
        "price": d["price"],
        "code": d["code"]
    }

    db["bots"].append(bot)
    save(db)
    return jsonify({"status": "added"})

# ---------- BUY ----------
@app.route("/unlock_bot", methods=["POST"])
def unlock():
    db = load()
    email = request.json["email"]
    bot_id = request.json["bot_id"]

    db["users"][email]["bots"].append(bot_id)
    save(db)

    return jsonify({"status": "unlocked"})

# ---------- MY BOTS ----------
@app.route("/mybots", methods=["POST"])
def mybots():
    db = load()
    email = request.json["email"]
    return jsonify(db["users"][email]["bots"])

# ---------- RUN ----------
if __name__ == "__main__":
    app.run(port=10000)