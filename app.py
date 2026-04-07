from flask import Flask, request, jsonify

app = Flask(__name__)

def run_model(data):
    temp = float(data.get("temp", 0))
    humidity = float(data.get("humidity", 0))
    soil = float(data.get("soil", 0))

    # Dummy logic for now
    if temp > 35 or soil < 20:
        return {"prediction": "ALERT", "confidence": 0.87}
    return {"prediction": "NORMAL", "confidence": 0.72}

@app.route("/", methods=["GET"])
def home():
    return "AI backend is running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json or {}
    result = run_model(data)

    # Later: also push result back to Arduino Cloud here
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)