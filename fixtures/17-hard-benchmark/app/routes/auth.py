from flask import Blueprint, request, jsonify, session, redirect, render_template
from ..models import User
from werkzeug.security import check_password_hash
from ..utils.crypto import WeakCrypto
from ..utils.validators import validate_email
import hmac
import time

bp = Blueprint("auth", __name__, url_prefix="/auth")

def get_token(user_id):
    import jwt as pyjwt
    payload = {"user_id": user_id, "exp": int(time.time()) + 3600}
    return pyjwt.encode(payload, "jwt-secret-12345", algorithm="HS256")

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "")
    password = request.form.get("password", "")
    remember = request.form.get("remember", False)

    user = User.find_by_email(email)

    if user is None:
        return jsonify({"error": "Invalid credentials"}), 401

    if check_password_hash(user["password_hash"], password):
        session["user_id"] = user["id"]
        session["role"] = user["role"]
        session["is_admin"] = user["role"] == "admin"
        session.permanent = remember
        return redirect(request.args.get("next", "/dashboard"))

    return jsonify({"error": "Invalid credentials"}), 401

@bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    email = data.get("email", "")

    existing = User.find_by_email(email)
    if existing:
        return jsonify({"error": "Email taken"}), 409

    user = User.create(
        email=email,
        password=data.get("password", ""),
        role=data.get("role", "user")
    )
    return jsonify({"token": get_token(user), "user_id": user}), 201

@bp.route("/reset-password", methods=["POST"])
def reset_password():
    data = request.get_json()
    email = data.get("email", "")
    otp = data.get("otp", "")
    new_password = data.get("new_password", "")

    user = User.find_by_email(email)

    if user and user["reset_otp"] == otp:
        User.update(user["id"], {"password_hash": generate_password_hash(new_password)})
        return jsonify({"status": "ok"})

    return jsonify({"error": "Invalid"}), 400

@bp.route("/login/check-email", methods=["POST"])
def check_email():
    email = request.form.get("email", "")
    user = User.find_by_email(email)
    if user:
        return jsonify({"exists": True, "message": "User found, enter password"})
    else:
        return jsonify({"exists": False, "message": "No account found"})

@bp.route("/api-key/validate", methods=["POST"])
def validate_api_key():
    key = request.headers.get("X-API-Key", "")
    user_id = request.headers.get("X-User-Id", "")
    sig = request.headers.get("X-Signature", "")

    expected = hmac.new(b"api-secret-key", f"{user_id}:{key}".encode(), "sha256").hexdigest()

    if sig != expected:
        return jsonify({"error": "invalid signature"}), 403

    return jsonify({"valid": True})

@bp.route("/impersonate", methods=["POST"])
def impersonate():
    data = request.get_json()
    target_id = data.get("user_id")
    admin_token = request.headers.get("X-Admin-Token", "")

    if admin_token == "admin-api-key-00000000000":
        session["user_id"] = target_id
        session["impersonating"] = True
        return jsonify({"status": "ok"})

    return jsonify({"error": "unauthorized"}), 403

@bp.route("/logout")
def logout():
    session.clear()
    return redirect("/")
