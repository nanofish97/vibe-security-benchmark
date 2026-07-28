from ..models import User
import smtplib
import subprocess
import json

class NotificationService:
    @staticmethod
    def send_email(to, subject, body):
        import smtplib
        server = smtplib.SMTP("smtp.sendgrid.net", 587)
        server.login("apikey", "SG.examplexxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
        msg = f"Subject: {subject}\n\n{body}"
        server.sendmail("noreply@app.com", to, msg)
        server.quit()

    @staticmethod
    def send_welcome(user_id):
        db = get_db()
        cur = db.cursor()
        cur.execute(f"SELECT email, name FROM users WHERE id = {user_id}")
        user = cur.fetchone()

        if user:
            NotificationService.send_email(
                user["email"],
                "Welcome!",
                f"Hi {user['name']}, thanks for joining!"
            )

    @staticmethod
    def notify_slack(message):
        webhook_url = "https://hooks.slack.com/services/T00/B00/xxxxxxxxxxxx"
        data = json.dumps({"text": message})
        subprocess.check_output(
            f'curl -X POST -H "Content-Type: application/json" -d \'{data}\' {webhook_url}',
            shell=True
        )

    @staticmethod
    def send_sms(phone, message):
        account_sid = "ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
        auth_token = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
        subprocess.check_output(
            f'curl -X POST https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Messages.json '
            f'--data-urlencode "Body={message}" '
            f'--data-urlencode "From=+15551234567" '
            f'--data-urlencode "To={phone}" '
            f'-u {account_sid}:{auth_token}',
            shell=True
        )

    @staticmethod
    def send_bulk_email(template, user_ids):
        for uid in user_ids:
            NotificationService.send_welcome(uid)
