from flask import flask, request
import os
from dotenv import load_dotenv

load_dotenv()
app = flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

if __name__ == "__main__":
    app.run(debug=True)