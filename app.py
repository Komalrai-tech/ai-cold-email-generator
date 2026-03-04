import os
import google.generativeai as genai
from flask import Flask, render_template, request, redirect, url_for, session
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Temporary user storage
users = {}

def generate_email(recipient_role, offer, tone):
    prompt = f"""
    Write a professional cold email.

    Recipient: {recipient_role}
    Offer: {offer}
    Tone: {tone}

    Include:
    - Subject line
    - Personalized greeting
    - Persuasive body
    - Clear call-to-action
    - Professional closing
    """

    response = model.generate_content(prompt)
    return response.text


@app.route("/")
def home():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if email in users and users[email] == password:
            session["user"] = email
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html", error="Invalid Credentials")

    return render_template("login.html")


@app.route("/register", methods=["POST"])
def register():
    email = request.form.get("email")
    password = request.form.get("password")

    users[email] = password
    session["user"] = email
    return redirect(url_for("dashboard"))


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    email_output = ""

    if request.method == "POST":
        recipient_role = request.form.get("recipient_role")
        offer = request.form.get("offer")
        tone = request.form.get("tone")

        email_output = generate_email(recipient_role, offer, tone)

    return render_template("dashboard.html", email_output=email_output)


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)