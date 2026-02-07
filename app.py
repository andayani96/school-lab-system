from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "school-lab-secret"

# Login sederhana
USERNAME = "admin"
PASSWORD = "admin123"

# Jadwal revisi
schedule = [
    {"time": "07:00 - 09:00", "status": "Kosong", "user": ""},
    {"time": "09:00 - 11:00", "status": "Kosong", "user": ""},
    {"time": "11:00 - 13:00", "status": "Kosong", "user": ""},
]

@app.route("/")
def index():
    if "login" not in session:
        return redirect("/login")
    return render_template("index.html", schedule=schedule)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        if request.form["username"] == USERNAME and request.form["password"] == PASSWORD:
            session["login"] = True
            return redirect("/")
        else:
            error = "Username atau password salah"
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/book", methods=["POST"])
def book():
    if "login" not in session:
        return redirect("/login")

    slot = int(request.form["slot"])
    name = request.form["name"]

    schedule[slot]["status"] = "Terpakai"
    schedule[slot]["user"] = name

    return redirect("/")

@app.route("/reset/<int:slot>")
def reset(slot):
    if "login" not in session:
        return redirect("/login")

    schedule[slot]["status"] = "Kosong"
    schedule[slot]["user"] = ""

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

