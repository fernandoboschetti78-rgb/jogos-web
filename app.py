from flask import Flask, request, render_template, session, redirect
import os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/pedra_papel_tesoura")
def pedra_papel_tesoura():
    return render_template("pedra_papel_tesoura.html")

if __name__ == "__main__":
    app.run(debug=True)

