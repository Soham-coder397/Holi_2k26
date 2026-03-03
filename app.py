from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "holi_secret_key"

# -------- DATABASE INIT --------
def init_db():
    conn = sqlite3.connect('wishes.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS wishes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            date TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# -------- HOME --------
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        conn = sqlite3.connect('wishes.db')
        c = conn.cursor()
        c.execute("INSERT INTO wishes (name, date) VALUES (?,?)", (name, date))
        conn.commit()
        conn.close()

        return redirect(url_for("wish", username=name))

    return render_template("index.html")


# -------- WISH PAGE --------
@app.route("/wish/<username>")
def wish(username):
    return render_template("wish.html", name=username)


# -------- ADMIN LOGIN --------
@app.route("/admin", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "2004":
            session["admin"] = True
            return redirect(url_for("dashboard"))

    return render_template("admin_login.html")


# -------- ADMIN DASHBOARD --------
@app.route("/dashboard")
def dashboard():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    conn = sqlite3.connect('wishes.db')
    c = conn.cursor()
    c.execute("SELECT * FROM wishes ORDER BY id ASC")
    data = c.fetchall()
    count = len(data)
    conn.close()

    return render_template("admin_dashboard.html", wishes=data, total=count)


# -------- DELETE --------
@app.route("/delete/<int:id>")
def delete(id):
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    conn = sqlite3.connect('wishes.db')
    c = conn.cursor()
    c.execute("DELETE FROM wishes WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for("dashboard"))


# -------- LOGOUT --------
@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect(url_for("admin_login"))


if __name__ == "__main__":
    app.run(debug=True)