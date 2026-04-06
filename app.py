from flask import Flask, render_template, request, jsonify
import numpy as np
import pickle

app = Flask(__name__)

model = pickle.load(open("Model.pkl", "rb"))
scaler = pickle.load(open("standar_scaler.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if data is None:
        return jsonify({"error": "Invalid JSON"}), 400

    try:
        # Convert dictionary to list in correct order
        features = [
            data["Telecom_Partner"],
            data["gender"],
            data["SeniorCitizen"],
            data["Partner"],
            data["Dependents"],
            data["tenure"],
            data["MonthlyCharges"],
            data["TotalCharges"],
            data["Region"],
            data["PhoneService"],
            data["MultipleLines"],
            data["InternetService"],
            data["OnlineSecurity"],
            data["OnlineBackup"],
            data["DeviceProtection"],
            data["TechSupport"],
            data["StreamingTV"],
            data["StreamingMovies"],
            data["Contract"],
            data["PaymentMethod"],
            data["PaperlessBilling"],
            data["DeviceType"]
        ]

        # Convert list → 2D array
        final_input = np.array([features])

        # Scale the input
        final_scaled = scaler.transform(final_input)

        # Prediction
        prediction = model.predict(final_scaled)[0]

        result = "Good Customer (No Churn)" if prediction == 0 else "Bad Customer (Will Churn)"

        return jsonify({"result": result})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)