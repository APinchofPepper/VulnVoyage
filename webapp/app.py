from flask import Flask, request, g, session, redirect, url_for, render_template, flash
import sqlite3
import os

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(APP_DIR, "data", "vulnvoyage.db")
FLAG_PATH = os.path.join(APP_DIR, "data", "flag.txt")

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "changeme_local_only")

def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = sqlite3.connect(DB_PATH)
        g._database = db
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db:
        db.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        uname = request.form.get("username", "")
        pwd = request.form.get("password", "")
        db = get_db()
        cur = db.cursor()
        # NOTE: NOTE VULNERABLE (uses parameters)
        cur.execute("SELECT username FROM users WHERE username=? AND password=?", (uname, pwd))
        row = cur.fetchone()
        if row:
            session["user"] = row[0]
            flash("Logged in as " + row[0])
            return redirect(url_for("index"))
        else:
            flash("Invalid credentials")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("Logged out")
    return redirect(url_for("index"))

@app.route("/user")
def user_profile():
    # INTENTIONAL SQLI: uses Python string formatting
    uname = request.args.get("username", "")
    db = get_db()
    cur = db.cursor()
    try:
        query = "SELECT id, username, password FROM users WHERE username = '%s'" % uname
        cur.execute(query)
        rows = cur.fetchall()
    except Exception as e:
        rows = []
    return render_template("profile.html", rows=rows, query=query)

@app.route("/comments", methods=["GET", "POST"])
def comments():
    db = get_db()
    cur = db.cursor()
    if request.method == "POST":
        user = session.get("user", "anonymous")
        comment = request.form.get("comment", "")
        # Stored XSS: comment is saved as is
        cur.execute("INSERT INTO comments (username, comment) VALUES (?, ?)", (user, comment))
        db.commit()
        flash("Comment posted")
        return redirect(url_for("comments"))
    cur.execute("SELECT username, comment FROM comments ORDER BY id DESC LIMIT 50")
    rows = cur.fetchall()
    return render_template("comments.html", rows=rows)

@app.route("/admin")
def admin():
    user = session.get("user")
    if user != "admin":
        flash("Admin access only")
        return redirect(url_for("index"))
    # Show the flag
    flag = ""
    if os.path.exists(FLAG_PATH):
        with open(FLAG_PATH, "r") as f:
            flag = f.read().strip()
    return render_template("admin.html", flag=flag)

if __name__ == "__main__":
    if not os.path.exists(DB_PATH):
        print("DB not found, run init_db.py or run container once to set up.")
    app.run(host="0.0.0.0", port=5000, debug=True)