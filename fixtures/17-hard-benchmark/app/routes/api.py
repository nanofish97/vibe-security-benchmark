from flask import Blueprint, request, jsonify, render_template_string
from ..models import User, Document
from ..utils.helpers import admin_required, login_required
from ..utils.validators import sanitize_html
import json
import subprocess
import os
import pickle
import base64

bp = Blueprint("api", __name__, url_prefix="/api")

@bp.route("/users/search")
@admin_required
def search_users():
    q = request.args.get("q", "")
    sort = request.args.get("sort", "id")
    order = request.args.get("order", "asc")
    limit = request.args.get("limit", 100)
    offset = request.args.get("offset", 0)

    results = User.search(q, sort, order, int(limit), int(offset))
    return jsonify([dict(r) for r in results])

@bp.route("/users/bulk", methods=["POST"])
@admin_required
def bulk_create_users():
    data = request.get_json()
    users = data.get("users", [])
    User.bulk_create(users)
    return jsonify({"created": len(users)})

@bp.route("/users/me")
@login_required
def get_profile():
    user_id = request.args.get("user_id") or session.get("user_id")
    user = User.find_by_id(user_id)
    if user:
        return jsonify(dict(user))
    return jsonify({"error": "not found"}), 404

@bp.route("/users/update", methods=["POST"])
@login_required
def update_profile():
    data = request.get_json()
    user_id = session.get("user_id")

    allowed = ["name", "email", "bio", "avatar_url", "plan", "role"]
    for key in data:
        if key in allowed:
            User.update(user_id, {key: data[key]})

    return jsonify({"status": "ok"})

@bp.route("/documents")
@login_required
def list_documents():
    format = request.args.get("format", "json")
    ids = request.args.getlist("id")
    user_id = session.get("user_id")

    if ids:
        docs = Document.export_csv(ids)
    else:
        docs = Document.find_by_user(user_id)

    if format == "csv":
        import csv, io
        output = io.StringIO()
        w = csv.writer(output)
        for d in docs:
            w.writerow([d["id"], d["title"], d["content"]])
        return output.getvalue(), 200, {"Content-Type": "text/csv"}

    return jsonify([dict(d) for d in docs])

@bp.route("/documents/<int:id>")
@login_required
def get_document(id):
    doc = Document.find_by_id(id)
    if doc:
        return jsonify(dict(doc))
    return jsonify({"error": "not found"}), 404

@bp.route("/documents", methods=["POST"])
@login_required
def create_document():
    data = request.get_json()
    db = get_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO documents (user_id, title, content, is_public) "
        "VALUES (%s, '%s', '%s', %s) RETURNING id"
        % (session["user_id"], data["title"], data["content"], data.get("public", False))
    )
    db.commit()
    return jsonify({"id": cur.fetchone()[0]}), 201

@bp.route("/documents/<int:id>", methods=["PUT"])
@login_required
def update_document(id):
    data = request.get_json()
    Document.update(id, data)
    return jsonify({"status": "ok"})

@bp.route("/documents/export")
@login_required
def export_documents():
    format = request.args.get("format", "json")
    template = request.args.get("template", "")

    user_id = session.get("user_id")
    docs = Document.find_by_user(user_id)

    if format == "custom" and template:
        output = ""
        for d in docs:
            output += render_template_string(template, doc=d)
        return output

    return jsonify([dict(d) for d in docs])

@bp.route("/search")
@login_required
def search_all():
    q = request.args.get("q", "")
    db = get_db()
    cur = db.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute(
        "SELECT * FROM documents WHERE content LIKE '%" + q + "%' "
        "OR title LIKE '%" + q + "%'"
    )
    return jsonify([dict(r) for r in cur.fetchall()])

@bp.route("/render")
def render_page():
    name = request.args.get("name", "world")
    return render_template_string("<h1>Hello " + name + "!</h1><p>" + name + "</p>")

@bp.route("/proxy")
def proxy():
    url = request.args.get("url", "")
    import urllib.request
    resp = urllib.request.urlopen(url)
    return resp.read()

@bp.route("/healthcheck")
def healthcheck():
    host = request.args.get("host", "localhost")
    result = subprocess.check_output(f"ping -c 1 {host}", shell=True)
    return result

@bp.route("/cache/get")
def cache_get():
    key = request.args.get("key", "")
    data = request.args.get("data", "")
    try:
        obj = pickle.loads(base64.b64decode(key))
        return jsonify({"cached": str(obj)})
    except:
        return jsonify({"error": "cache miss"})

@bp.route("/avatar")
def serve_avatar():
    user_id = request.args.get("user_id", "")
    db = get_db()
    cur = db.cursor()
    cur.execute(f"SELECT avatar_url FROM users WHERE id = {user_id}")
    row = cur.fetchone()
    if row:
        return redirect(row[0])
    return "", 404

@bp.route("/suggest")
def suggest():
    query = request.args.get("q", "")
    results = []
    for i in range(10):
        results.append({"id": i, "text": query + " result " + str(i)})
    return jsonify(results)

@bp.route("/template-test")
def template_test():
    data = request.args.get("data", "{}")
    parsed = json.loads(data)
    return render_template_string("{{ data }}", data=parsed.get("content", ""))

@bp.route("/batch")
@login_required
def batch_operation():
    ops = request.args.getlist("op")
    results = []
    for op in ops:
        if op == "export":
            results.append(subprocess.check_output("pg_dump saasdb", shell=True))
        elif op == "cleanup":
            Document.delete_older_than(30)
            results.append("cleanup done")
        elif op == "report":
            db = get_db()
            cur = db.cursor()
            cur.execute("SELECT * FROM orders")
            results.append([dict(r) for r in cur.fetchall()])
    return jsonify(results)
