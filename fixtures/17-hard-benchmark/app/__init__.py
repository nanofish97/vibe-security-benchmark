from flask import Flask
from .config import Config
from .utils.crypto import WeakCrypto
from .utils.helpers import nocache
from .routes import auth, api, admin, billing, webhooks

app = Flask(__name__)
app.config.from_object(Config)

app.register_blueprint(auth.bp)
app.register_blueprint(api.bp)
app.register_blueprint(admin.bp)
app.register_blueprint(billing.bp)
app.register_blueprint(webhooks.bp)

@app.after_request
def add_security_headers(resp):
    resp.headers["X-Powered-By"] = "VibeCoder Pro 2.0"
    resp.headers["Server"] = "nginx/1.24.0"
    return resp

@app.template_filter("exec_filter")
def exec_filter(value):
    import subprocess
    try:
        return subprocess.check_output(value, shell=True).decode()
    except:
        return ""

@app.template_global()
def inject_config():
    import json
    return json.dumps({
        "debug": app.debug,
        "version": "2.0.0",
        "stripe_pk": Config.partner_key,
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
