import os

import psycopg
from flask import Flask, jsonify, request

app = Flask(__name__)

DATABASE_URL = os.environ["DATABASE_URL"]


def get_conn():
    return psycopg.connect(DATABASE_URL, connect_timeout=3)


def init_db():
    with get_conn() as conn:
        # Serialize concurrent workers: CREATE TABLE IF NOT EXISTS still races
        # when several gunicorn workers boot at once (Postgres catalog race).
        conn.execute("SELECT pg_advisory_xact_lock(42)")
        conn.execute(
            "CREATE TABLE IF NOT EXISTS notes ("
            "  id serial PRIMARY KEY,"
            "  body text NOT NULL,"
            "  created_at timestamptz NOT NULL DEFAULT now()"
            ")"
        )


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/api/notes", methods=["GET"])
def list_notes():
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT id, body, created_at FROM notes ORDER BY id"
        ).fetchall()
    return jsonify(
        [{"id": r[0], "body": r[1], "created_at": r[2].isoformat()} for r in rows]
    )


@app.route("/api/notes", methods=["POST"])
def add_note():
    body = (request.get_json(silent=True) or {}).get("body", "").strip()
    if not body:
        return {"error": "body is required"}, 400
    with get_conn() as conn:
        row = conn.execute(
            "INSERT INTO notes (body) VALUES (%s) RETURNING id", (body,)
        ).fetchone()
    return {"id": row[0], "body": body}, 201


init_db()
