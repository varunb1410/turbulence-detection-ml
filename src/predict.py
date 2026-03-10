import pickle
import numpy as np

# Load trained model
model = pickle.load(open("../models/turbulence_model.pkl", "rb"))

def predict_turbulence(wind_speed, temperature, altitude):

    features = np.array([[wind_speed, temperature, altitude]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        return "Turbulence Expected"
    else:
        return "Stable Flight"


# Example test
result = predict_turbulence(22, -6, 35000)

print("Prediction:", result)