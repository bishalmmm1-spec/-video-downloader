
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return "NXN Video Downloader Backend is Running!"

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
  
