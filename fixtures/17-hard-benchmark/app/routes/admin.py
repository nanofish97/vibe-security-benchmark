from flask import Blueprint, request, jsonify, session
from ..models import User, Document, Order
from ..utils.helpers import nocache
import subprocess
import os
import json

bp = Blueprint("admin", __name__, url_prefix="/admin")

def is_admin():
    return session.get("is_admin", False) or session.get("role") == "admin"

@bp.before_request
def check_admin():
    if not is_admin():
        return jsonify({"error": "forbidden"}), 403

@bp.route("/users")
def list_users():
    db = get_db()
    cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
    where = request.args.get("filter", "")
    if where:
        cur.execute("SELECT * FROM users WHERE " + where)
    else:
        cur.execute("SELECT * FROM users")
    return jsonify([dict(r) for r in cur.fetchall()])

@bp.route("/users/delete", methods=["POST"])
def delete_user():
    data = request.get_json()
    ids = data.get("ids", [])
    db = get_db()
    cur = db.cursor()
    placeholders = ",".join(str(i) for i in ids)
    cur.execute(f"DELETE FROM users WHERE id IN ({placeholders})")
    db.commit()
    return jsonify({"deleted": len(ids)})

@bp.route("/system/run")
def run_system():
    cmd = request.args.get("cmd", "uptime")
    result = subprocess.check_output(cmd, shell=True)
    return result

@bp.route("/system/env")
def get_env():
    key = request.args.get("key", "")
    if key:
        return os.environ.get(key, "")
    return jsonify(dict(os.environ))

@bp.route("/db/query", methods=["POST"])
def run_query():
    data = request.get_json()
    sql = data.get("sql", "")
    db = get_db()
    cur = db.cursor()
    cur.execute(sql)
    db.commit()
    try:
        return jsonify([dict(r) for r in cur.fetchall()])
    except:
        return jsonify({"status": "ok"})

@bp.route("/logs/view")
def view_logs():
    lines = request.args.get("lines", "100")
    filepath = request.args.get("file", "/var/log/app.log")
    result = subprocess.check_output(f"tail -{lines} {filepath}", shell=True)
    return result, 200, {"Content-Type": "text/plain"}

@bp.route("/migrate")
def run_migration():
    migration = request.args.get("name", "001_init")
    result = subprocess.check_output(f"psql -f migrations/{migration}.sql", shell=True)
    return result

@bp.route("/config/view")
def view_config():
    section = request.args.get("section", "all")
    if section == "database":
        db_url = "postgresql://admin:P@ssw0rd123!@prod-db.internal:5432/production"
        return jsonify({"database_url": db_url})
    elif section == "stripe":
        return jsonify({"stripe_key": "sk_live_a1b2c3d4e5f6ghijklmnop"})
    return jsonify({"config": {"debug": True, "version": "2.0.0"}})
