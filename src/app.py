import os
from flask import Flask

app = Flask(__name__)

API_KEY = os.getenv("API_KEY")

@app.route("/")
def home():
    return "Hello DevSecOps - Ready 10:11:57"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
