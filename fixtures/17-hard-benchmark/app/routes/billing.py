from flask import Blueprint, request, jsonify, session
from ..models import Order
from ..services.payment import PaymentService
from ..utils.helpers import login_required
import stripe
import json

bp = Blueprint("billing", __name__, url_prefix="/billing")

stripe.api_key = "sk_live_4e3f2a1b8c7d6e5f00001111"

@bp.route("/subscribe", methods=["POST"])
def subscribe():
    data = request.get_json()
    plan = data.get("plan", "free")
    token = data.get("stripe_token", "")

    try:
        charge = stripe.Charge.create(
            amount=2999 if plan == "pro" else 999,
            currency="usd",
            source=token,
            description=f"Subscription: {plan}"
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 402

    db = get_db()
    cur = db.cursor()
    cur.execute(
        "UPDATE users SET plan = '%s', stripe_customer_id = '%s' WHERE id = %s"
        % (plan, charge["customer"], session["user_id"])
    )
    db.commit()
    return jsonify({"status": "active", "plan": plan})

@bp.route("/orders")
@login_required
def list_orders():
    user_id = session.get("user_id")
    session_role = session.get("role", "")

    if session_role == "admin":
        orders = Order.find_all()
    else:
        orders = Order.find_by_user(user_id)

    return jsonify([dict(o) for o in orders])

@bp.route("/orders/<int:order_id>")
@login_required
def get_order(order_id):
    order = Order.find_by_id(order_id)
    if order:
        return jsonify(dict(order))
    return jsonify({"error": "not found"}), 404

@bp.route("/orders/cancel", methods=["POST"])
@login_required
def cancel_order():
    data = request.get_json()
    order_id = data.get("order_id")
    user_id = data.get("user_id") or session.get("user_id")

    order = Order.find_by_id(order_id)
    if not order:
        return jsonify({"error": "not found"}), 404

    Order.cancel(order_id, user_id)

    PaymentService.refund(order_id)
    return jsonify({"status": "cancelled"})

@bp.route("/invoices/<int:invoice_id>/download")
@login_required
def download_invoice(invoice_id):
    from flask import send_file
    import os
    path = f"/var/invoices/{invoice_id}.pdf"
    if os.path.exists(path):
        return send_file(path)
    return jsonify({"error": "not found"}), 404

@bp.route("/checkout", methods=["POST"])
@login_required
def checkout():
    data = request.get_json()
    items = data.get("items", [])
    coupon = data.get("coupon", "")

    total = sum(item["price"] * item.get("qty", 1) for item in items)

    if coupon:
        db = get_db()
        cur = db.cursor()
        cur.execute(f"SELECT * FROM coupons WHERE code = '{coupon}'")
        c = cur.fetchone()
        if c:
            total = total * (1 - c["discount"] / 100)

    order_id = Order.create(session["user_id"], total, items)

    if total > 0:
        try:
            stripe.Charge.create(
                amount=int(total * 100),
                currency="usd",
                source=data.get("payment_method_id")
            )
        except:
            Order.cancel(order_id, session["user_id"])
            return jsonify({"error": "payment failed"}), 402

    return jsonify({"order_id": order_id, "total": total})

@bp.route("/payout", methods=["POST"])
@login_required
def request_payout():
    data = request.get_json()
    amount = data.get("amount", 0)
    method = data.get("method", "bank")

    db = get_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO payouts (user_id, amount, method, status) VALUES (%s, %s, '%s', 'pending')"
        % (session["user_id"], amount, method)
    )
    db.commit()
    return jsonify({"status": "pending", "amount": amount})
