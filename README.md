# Turbulence Detection System using Machine Learning

## Project Overview

This project develops a machine learning system that predicts aircraft turbulence using environmental flight parameters such as wind speed, temperature, and altitude. The goal is to demonstrate an end-to-end ML pipeline including data analysis, model training, evaluation, and deployment through a REST API.

---

## Features

* Exploratory Data Analysis (EDA) of turbulence dataset
* Machine Learning model using **Random Forest Classifier**
* Model evaluation using accuracy, confusion matrix, precision, and recall
* Feature importance analysis
* Model persistence using **Pickle**
* REST API deployment using **Flask**

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* Flask
* Streamlit

---

## Project Structure

```
turbulence_detection_system
│
├── data
│   └── turbulence_data.csv
│
├── notebooks
│   └── analysis.ipynb
│
├── src
│   └── predict.py
│
├── models
│   └── turbulence_model.pkl
│
├── api
│   └── app.py
│
├── requirements.txt
└── README.md
```

---

## Machine Learning Workflow

1. Data Collection
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Model Training (Random Forest)
5. Model Evaluation
6. Model Saving
7. Prediction System
8. API Deployment

---

## Running the Project

### Install Dependencies

```
pip install -r requirements.txt
```

### Run the API

```
python api/app.py
```

### API Endpoint

POST request to:

```
http://127.0.0.1:5000/predict
```

Example Request:

```
{
 "wind_speed": 25,
 "temperature": -6,
 "altitude": 35000
}
```

Example Response:

```
{
 "prediction": "Turbulence Expected"
}
```

---

## Future Improvements

* Use a larger aviation turbulence dataset
* Implement additional ML models such as XGBoost
* Build a real-time visualization dashboard using Streamlit
* Deploy the model using Docker and cloud services

---

## Author

Ilapakurthy Lakshmi Nivas
Bhuvanagiri Varun