from flask import Flask, request, render_template, session, redirect
import os
from dotenv import load_dotenv
import random 

load_dotenv("senha.env")
app = Flask(__name__)
app.secret_key = os.getenv("senha")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/pedra_papel_tesoura")
def pedra_papel_tesoura():
    lose_message = session.pop("lose_message", "")
    win_message = session.pop("win_message", "")
    draw_message = session.pop("draw_message", "")
    return render_template("jokenpo.html", lose_message=lose_message, win_message=win_message, draw_message=draw_message)

@app.route("/jokenpo", methods=["POST"])
def jokenpo():
    resultado = random.randint(1, 3)
    if resultado == 1:
        session["win_message"] = "Você ganhou!"
    elif resultado == 2:
        session["lose_message"] = "Você perdeu!"
    else:
        session["draw_message"] = "Empate!"

    return redirect("/pedra_papel_tesoura")

if __name__ == "__main__":
    app.run(debug=True)

