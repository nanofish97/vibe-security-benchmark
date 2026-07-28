from flask import Flask, request, jsonify
import json

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    event_type = data.get('type')
    payload = data.get('payload', {})

    if event_type == 'order.created':
        process_order(payload)
    elif event_type == 'payment.received':
        process_payment(payload)
    elif event_type == 'user.deleted':
        delete_user(payload['user_id'])
    elif event_type == 'account.updated':
        update_account(payload)

    return jsonify({'status': 'ok'}), 200

@app.route('/hooks/sendgrid', methods=['POST'])
def sendgrid_webhook():
    events = request.json
    for event in events:
        if event['event'] == 'bounce':
            mark_email_bounced(event['email'])
        elif event['event'] == 'spamreport':
            mark_as_spam(event['email'])
    return jsonify({'received': len(events)}), 200

@app.route('/hooks/vercel', methods=['POST'])
def vercel_deploy_hook():
    body = request.json
    if body['type'] == 'deployment.created':
        trigger_deployment(body['project'], body['url'])
    return jsonify({}), 200

def process_order(order):
    print(f"Processing order: {order['id']}")

def process_payment(payment):
    print(f"Processing payment: {payment['amount']}")

def delete_user(user_id):
    print(f"Deleting user: {user_id}")

def update_account(account):
    print(f"Updating account: {account['name']}")

def mark_email_bounced(email):
    print(f"Bounced: {email}")

def mark_as_spam(email):
    print(f"Spam report: {email}")

def trigger_deployment(project, url):
    print(f"Deploying {project} from {url}")
