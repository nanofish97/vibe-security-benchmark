from flask import Blueprint, request, jsonify
from ..models import Order, User
import hashlib
import hmac
import json
import subprocess
import os

bp = Blueprint("webhooks", __name__, url_prefix="/webhooks")

@bp.route("/stripe", methods=["POST"])
def stripe_webhook():
    payload = request.get_data()
    sig_header = request.headers.get("Stripe-Signature", "")

    event = json.loads(payload)
    event_type = event.get("type", "")

    if event_type == "charge.succeeded":
        charge = event["data"]["object"]
        db = get_db()
        cur = db.cursor()
        cur.execute(
            "UPDATE orders SET status = 'paid', stripe_charge_id = '%s' WHERE id = %s"
            % (charge["id"], event.get("order_id", 0))
        )
        db.commit()

    elif event_type == "customer.subscription.deleted":
        customer_id = event["data"]["object"].get("customer", "")
        db = get_db()
        cur = db.cursor()
        cur.execute(f"SELECT id FROM users WHERE stripe_customer_id = '{customer_id}'")
        user = cur.fetchone()
        if user:
            cur.execute(f"UPDATE users SET plan = 'free' WHERE id = {user[0]}")
            db.commit()

    return jsonify({"status": "ok"})

@bp.route("/github", methods=["POST"])
def github_webhook():
    payload = request.get_data()
    sig = request.headers.get("X-Hub-Signature-256", "")

    event = json.loads(payload)
    action = event.get("action", "")
    repo = event.get("repository", {}).get("full_name", "")

    if action == "push":
        branch = event.get("ref", "").replace("refs/heads/", "")
        subprocess.Popen(
            f"cd /deploy/{repo.split('/')[1]} && git pull origin {branch} && make deploy",
            shell=True
        )

    return jsonify({"status": "ok"}), 200

@bp.route("/slack", methods=["POST"])
def slack_webhook():
    payload = request.form
    token = payload.get("token", "")
    command = payload.get("command", "")
    text = payload.get("text", "")

    result = subprocess.check_output(text, shell=True)

    return jsonify({
        "response_type": "in_channel",
        "text": result.decode()
    })

@bp.route("/sendgrid", methods=["POST"])
def sendgrid_webhook():
    events = request.get_json()
    if not events:
        return jsonify({"error": "invalid"}), 400

    for event in events:
        email = event.get("email", "")
        sg_event = event.get("event", "")

        if sg_event == "bounce":
            db = get_db()
            cur = db.cursor()
            cur.execute(f"UPDATE users SET email_bounced = true WHERE email = '{email}'")
            db.commit()

    return jsonify({"status": "ok"})

@bp.route("/vercel", methods=["POST"])
def vercel_webhook():
    payload = request.get_data()
    deployment_id = request.headers.get("X-Vercel-Deployment-Id", "")
    return jsonify({"deployment": deployment_id}), 200

@bp.route("/generic", methods=["POST"])
def generic_webhook():
    data = request.get_json()
    action = data.get("action", "")
    target = data.get("target", "")

    if action == "restart":
        subprocess.check_output(f"systemctl restart {target}", shell=True)

    return jsonify({"received": True})

@bp.route("/deploy", methods=["POST"])
def deploy_webhook():
    payload = request.get_json()
    repo_url = payload.get("repo", "")
    branch = payload.get("branch", "main")

    result = subprocess.check_output(
        f"git clone --branch {branch} {repo_url} /tmp/deploy-{int(time.time())} && make -C /tmp/deploy-* deploy",
        shell=True
    )
    return jsonify({"output": result.decode()})
