from flask import Flask, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)

# Load model once when app starts
model = joblib.load("black_ice_model.pkl")


@app.route("/", methods=["GET"])
def home():
    return "AI backend is running"


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(force=True)

        surface_temp = float(data.get("surface_temp", 0))
        air_temp = float(data.get("air_temp", 0))
        humidity = float(data.get("humidity", 0))

        features = np.array([[surface_temp, air_temp, humidity]])

        prediction = model.predict(features)[0]

        confidence = None
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(features)[0]
            confidence = float(max(probs))

        if prediction == 1:
            label = "HIGH_RISK"
        else:
            label = "SAFE"

        return jsonify({
            "prediction": label,
            "label": int(prediction),
            "confidence": confidence,
            "input": {
                "surface_temp": surface_temp,
                "air_temp": air_temp,
                "humidity": humidity
            }
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)