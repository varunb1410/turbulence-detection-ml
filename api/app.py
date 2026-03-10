from flask import Flask, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
model = pickle.load(open("../models/turbulence_model.pkl", "rb"))

@app.route("/")
def home():
    return "Turbulence Detection API Running"

@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    wind_speed = data["wind_speed"]
    temperature = data["temperature"]
    altitude = data["altitude"]

    features = np.array([[wind_speed, temperature, altitude]])

    prediction = model.predict(features)[0]

    if prediction == 1:
        result = "Turbulence Expected"
    else:
        result = "Stable Flight"

    return jsonify({"prediction": result})


if __name__ == "__main__":
    app.run(debug=True)