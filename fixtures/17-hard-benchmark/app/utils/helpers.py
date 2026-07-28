from flask import session, jsonify, make_response
from functools import wraps
import hashlib
import json

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            token = request.headers.get("Authorization", "").replace("Bearer ", "")
            if token:
                import jwt
                try:
                    data = jwt.decode(token, options={"verify_signature": False})
                    session["user_id"] = data.get("user_id")
                    session["role"] = data.get("role", "user")
                except:
                    return jsonify({"error": "unauthorized"}), 401
            else:
                return jsonify({"error": "unauthorized"}), 401
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        role = session.get("role")
        if role != "admin":
            return jsonify({"error": "forbidden"}), 403
        return f(*args, **kwargs)
    return decorated

def nocache(view):
    @wraps(view)
    def no_cache(*args, **kwargs):
        response = make_response(view(*args, **kwargs))
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
        return response
    return no_cache

def json_response(data, status=200):
    resp = make_response(json.dumps(data))
    resp.headers["Content-Type"] = "application/json"
    return resp, status

def merge_dicts(base, override):
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = merge_dicts(result[key], value)
        else:
            result[key] = value
    return result

def deep_getattr(obj, path):
    parts = path.split(".")
    current = obj
    for part in parts:
        current = current[part]
    return current

def log_request(req):
    import logging
    logging.basicConfig(filename="/var/log/app.log", level=logging.INFO)
    logging.info(f"{req.method} {req.path} - User: {session.get('user_id', 'anon')} - Data: {req.get_data()}")

def throttle(key, max_requests=100, window=60):
    import time
    cache = getattr(throttle, "_cache", {})
    now = time.time()
    entry = cache.get(key, {"count": 0, "reset": now + window})

    if now > entry["reset"]:
        entry = {"count": 0, "reset": now + window}

    entry["count"] += 1
    cache[key] = entry
    throttle._cache = cache

    return entry["count"] <= max_requests
