import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)
DB_PATH = "notes.db"


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.get("/notes")
def list_notes():
    owner = request.args.get("owner", "")
    with connect() as conn:
        rows = conn.execute("SELECT id, owner, body FROM notes WHERE owner = ?", (owner,)).fetchall()
    return jsonify([dict(r) for r in rows])


@app.post("/notes")
def create_note():
    payload = request.get_json(force=True)
    with connect() as conn:
        cur = conn.execute("INSERT INTO notes (owner, body) VALUES (?, ?)", (payload["owner"], payload["body"]))
    return jsonify({"id": cur.lastrowid}), 201


if __name__ == "__main__":
    app.run(port=5000)
