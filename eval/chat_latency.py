"""Chat delivery latency: 3 s polling vs Supabase Broadcast, in a throwaway schema.

Runs against the database and Realtime project in backend/.env. See chat_latency.md.
"""

import argparse
import json
import os
import secrets
import subprocess
import sys
import threading
from pathlib import Path
from uuid import uuid4

HERE = Path(__file__).resolve().parent
BACKEND = HERE.parent / "backend"
sys.path.insert(0, str(BACKEND))

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--messages", type=int, default=60, help="messages sent per method")
parser.add_argument("--out", type=Path, default=HERE / "chat_latency_results.json")
parser.add_argument("--allow-hosted", action="store_true",
                    help="allow creating a temporary schema in a non-local database")
args = parser.parse_args()
if args.messages < 1:
    parser.error("--messages must be at least 1")

# A random key keeps benchmark channel names apart from any real student's channel.
os.environ["FLASK_SECRET_KEY"] = secrets.token_hex(32)

from dotenv import load_dotenv

load_dotenv(BACKEND / ".env")

import psycopg
from psycopg import sql
from psycopg.conninfo import conninfo_to_dict
from werkzeug.serving import make_server

import app as portal
from common.temp_schema import LOCAL_HOSTS
from database import connect_database
from fake_embedder import FakeEmbedder
from live_updates import settings
from migrate import MIGRATIONS, migration_sql
from test_seeds import seed_students

url = portal.app.config["SUPABASE_DB_URL"]
if not url or not settings():
    parser.error("Set the Supabase database and Realtime values in backend/.env.")
if conninfo_to_dict(url).get("host") not in LOCAL_HOSTS and not args.allow_hosted:
    parser.error("SUPABASE_DB_URL is not local. Pass --allow-hosted to create a temporary schema there.")
schema = "bench_" + uuid4().hex


def isolated_sql(path):
    text = migration_sql(path).replace("public.", schema + ".")
    # No foreign keys into the real auth.users table.
    text = text.replace(" REFERENCES auth.users(id)", "")
    return text


with psycopg.connect(url, autocommit=True, prepare_threshold=None) as db:
    db.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
print("created", schema, flush=True)
server = None
try:
    with connect_database(url, schema) as db:
        for path in sorted(MIGRATIONS.glob("*.sql")):
            # This one edits the live Realtime publication; the benchmark does not need it.
            if "revoke_anon_realtime" in path.name:
                continue
            db.execute(isolated_sql(path), prepare=False)
    portal.app.config["TEST_DB_SCHEMA"] = schema
    portal.app.config["EMBEDDER"] = FakeEmbedder()
    pairs = {}
    with connect_database(url, schema) as db:
        found = db.execute("SELECT current_schema() AS s").fetchone()["s"]
        assert found == schema, "search_path is not isolated"
        seed_students(db)
        ids = [row["id"] for row in db.execute(f"SELECT id FROM {schema}.students ORDER BY id")]
        assert len(ids) == 4
        serializer = portal.app.session_interface.get_signing_serializer(portal.app)
        for student_id in ids:
            db.execute("INSERT INTO accounts (student_id, email, password_hash) VALUES (%s, %s, 'unused')",
                       (student_id, f"bench{student_id}@example.invalid"))
        for mode, (sender, recipient) in zip(("polling", "realtime"), (ids[:2], ids[2:])):
            request_id = db.execute(
                "INSERT INTO advice_requests (sender_id, recipient_id, course_code, advice_topic, message, status) "
                "VALUES (%s, %s, 'CSC 510', 'Projects', 'benchmark', 'accepted') RETURNING id",
                (sender, recipient)).fetchone()["id"]
            cookie = lambda s: portal.app.config["SESSION_COOKIE_NAME"] + "=" + serializer.dumps(
                {"student_id": s, "auth_version": 0})
            pairs[mode] = {"request": request_id, "sender": cookie(sender), "recipient": cookie(recipient)}
    server = make_server("127.0.0.1", 0, portal.app, threaded=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    subprocess.run(["node", str(HERE / "chat_latency_client.mjs"), str(args.out.resolve()), str(args.messages)],
                   input=json.dumps({"base": f"http://127.0.0.1:{server.server_port}", "pairs": pairs}),
                   text=True, check=True, timeout=1500)
finally:
    if server:
        server.shutdown()
    with psycopg.connect(url, autocommit=True, prepare_threshold=None) as db:
        db.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))
        left = db.execute("SELECT count(*) FROM pg_namespace WHERE nspname = %s", (schema,)).fetchone()[0]
    print("dropped", schema, "remaining:", left, flush=True)
