from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)
CORS(app)

# Load models & scaler
MODEL_PATH = "models"
log_model = joblib.load(f"{MODEL_PATH}/logistic_model.pkl")
rf_model = joblib.load(f"{MODEL_PATH}/rf_model.pkl")
scaler = joblib.load(f"{MODEL_PATH}/scaler.pkl")  # trained on only Time + Amount

@app.route("/")
def home():
    return "💳 Credit Card Fraud Detection API is running!"

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        # Model selection
        model_choice = data.get("model", "rf").lower()
        model = rf_model if model_choice == "rf" else log_model

        # Extract features
        time_val = float(data.get("time", 0))
        amount_val = float(data.get("amount", 0))

        # Prepare DataFrame for scaler
        df = pd.DataFrame([[time_val, amount_val]], columns=['Time', 'Amount'])

        # Scale features
        X_scaled = scaler.transform(df)

        # Predict
        pred = int(model.predict(X_scaled)[0])
        prob = float(model.predict_proba(X_scaled)[0][1]) * 100  # convert to percentage
        prob = round(prob, 2)

        return jsonify({
            "prediction": pred,
            "probability": prob
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
