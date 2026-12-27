from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import json

app = Flask(__name__)
app.secret_key = "secret_key"  # Secret key for session management

# Load user and song data
with open("data/users.json", "r") as f:
    users = json.load(f)

with open("data/songs.json", "r") as f:
    songs = json.load(f)

@app.route("/")
def welcome():
    return render_template("welcome.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username in users and users[username] == password:
            session["username"] = username
            return redirect(url_for("chatbot"))
        return render_template("login.html", error="Invalid credentials")
    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username in users:
            return render_template("signup.html", error="Username already exists")
        users[username] = password
        with open("data/users.json", "w") as f:
            json.dump(users, f)
        return redirect(url_for("login"))
    return render_template("signup.html")

@app.route("/chatbot")
def chatbot():
    if "username" not in session:
        return redirect(url_for("login"))
    return render_template("chatbot.html", username=session["username"])

@app.route("/recommend", methods=["POST"])
def recommend():
    mood = request.json.get("mood")
    recommendations = songs.get(mood, [])
    return jsonify(recommendations)

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("thank_you"))

@app.route("/thank_you")
def thank_you():
    return render_template("thank_you.html")

if __name__ == "__main__":
    app.run(debug=True)
