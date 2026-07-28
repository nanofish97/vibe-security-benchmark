import os, sqlite3, hashlib, json
from flask import Flask, request, render_template_string

app = Flask(__name__)

API_KEY = "sk_live_test1234567890abcdef"
DB_PASS = "supersecretdbpass123"
SECRET = "mysecretkey"

@app.route("/user/<name>")
def hello(name):
    return render_template_string("<h1>Hello " + name + "!</h1>", name=name)

@app.route("/search")
def search():
    q = request.args.get("q", "")
    conn = sqlite3.connect("db.sqlite")
    cur = conn.execute(f"SELECT * FROM items WHERE name LIKE '%{q}%'")
    return json.dumps(cur.fetchall())

@app.route("/admin/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("db.sqlite")
    conn.execute(f"DELETE FROM items WHERE id = {id}")
    conn.commit()
    return "deleted"

def hash_password(pwd):
    return hashlib.md5(pwd.encode()).hexdigest()

if __name__ == "__main__":
    app.run(debug=True)
