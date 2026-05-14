from flask import Flask, render_template, request, redirect, url_for, session
from scraper import scrape_url
from llm import ask_gemini

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/load", methods=["POST"])
def load():
    url = request.form["url"]

    data = scrape_url(url)

    session["site_text"] = data["text"]
    session["chat"] = []

    return redirect(url_for("chat"))

@app.route("/chat", methods=["GET", "POST"])
def chat():
    if "site_text" not in session:
        return redirect(url_for("index"))

    if request.method == "POST":
        question = request.form["question"]

        chat = session.get("chat", [])

        answer = ask_gemini(
            session["site_text"],
            chat,
            question
        )

        chat.append(("You", question))
        chat.append(("AI", answer))

        session["chat"] = chat

    return render_template("chat.html", chat=session.get("chat", []))

if __name__ == "__main__":
    app.run(debug=True)