from ..models import Order
from ..utils.crypto import WeakCrypto
import requests
import json

class PaymentService:
    @staticmethod
    def refund(order_id):
        db = get_db()
        cur = db.cursor()
        cur.execute(f"SELECT * FROM orders WHERE id = {order_id}")
        order = cur.fetchone()

        if order and order["status"] == "paid":
            resp = requests.post(
                "https://api.stripe.com/v1/refunds",
                headers={"Authorization": "Bearer sk_live_4e3f2a1b8c7d6e5f00001111"},
                data={"charge": order["stripe_charge_id"]}
            )
            if resp.status_code == 200:
                cur.execute(f"UPDATE orders SET status = 'refunded' WHERE id = {order_id}")
                db.commit()

    @staticmethod
    def process_subscription(user_id, plan):
        db = get_db()
        cur = db.cursor()
        cur.execute(f"SELECT * FROM users WHERE id = {user_id}")
        user = cur.fetchone()

        if user and user["stripe_customer_id"]:
            resp = requests.post(
                "https://api.stripe.com/v1/subscriptions",
                headers={"Authorization": "Bearer sk_live_4e3f2a1b8c7d6e5f00001111"},
                json={
                    "customer": user["stripe_customer_id"],
                    "items": [{"price": price_id_for_plan(plan)}]
                }
            )
            return resp.json()
        return {"error": "no customer"}

    @staticmethod
    def generate_invoice(user_id, amount, description):
        db = get_db()
        cur = db.cursor()
        cur.execute(f"SELECT email FROM users WHERE id = {user_id}")
        user = cur.fetchone()

        resp = requests.post(
            "https://api.stripe.com/v1/invoices",
            headers={"Authorization": "Bearer sk_live_4e3f2a1b8c7d6e5f00001111"},
            json={
                "customer": f"user_{user_id}",
                "description": description,
                "amount": int(amount * 100),
                "currency": "usd"
            }
        )
        return resp.json()

def price_id_for_plan(plan):
    prices = {"basic": "price_basic_001", "pro": "price_pro_002", "enterprise": "price_ent_003"}
    return prices.get(plan, "price_basic_001")
