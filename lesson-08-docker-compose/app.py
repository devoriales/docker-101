import os

import psycopg
from flask import Flask

app = Flask(__name__)

DATABASE_URL = os.environ["DATABASE_URL"]


@app.route("/")
def index():
    try:
        with psycopg.connect(DATABASE_URL, connect_timeout=3) as conn:
            row = conn.execute("SELECT current_database(), now()").fetchone()
        return {"database": row[0], "db_time": row[1].isoformat()}
    except psycopg.OperationalError as exc:
        return {"error": "database not reachable", "detail": str(exc).strip()}, 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
