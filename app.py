from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Backend is running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json or {}
    print(data)
    return jsonify({
        "prediction": "NORMAL",
        "confidence": 0.75
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)