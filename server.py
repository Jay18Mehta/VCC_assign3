from flask import Flask
import multiprocessing
import time

app = Flask(__name__)

@app.route("/")
def home():
    return "Server running."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)