import os
from flask import Flask

app = Flask(__name__)

API_KEY = os.getenv("API_KEY")

@app.route("/")
def home():
    return "Hello DevSecOps - Demo 10:02:30"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
