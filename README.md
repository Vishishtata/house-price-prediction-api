# 🏡 California House Price Prediction API

A machine learning REST API built with **FastAPI** that predicts California house prices using the California Housing Dataset from scikit-learn.

The project supports:

* Single house price prediction through a JSON request
* Batch predictions using CSV file uploads
* Model health monitoring endpoint
* Automatic request validation using Pydantic
* Downloadable CSV predictions

---

# Features

* Random Forest Regression model
* FastAPI REST API
* CSV batch prediction
* Automatic input validation
* Health check endpoint
* Download predictions as CSV
* Easy deployment

---

# Tech Stack

* Python
* FastAPI
* Scikit-learn
* Pandas
* Joblib
* Pydantic
* Uvicorn

---

# Dataset

This project uses the **California Housing Dataset** available directly from scikit-learn.

Target variable:

* Median House Value (in hundreds of thousands of dollars)

Input features:

| Feature    | Description                     |
| ---------- | ------------------------------- |
| MedInc     | Median income in the block      |
| HouseAge   | Average house age               |
| AveRooms   | Average number of rooms         |
| AveBedrms  | Average number of bedrooms      |
| Population | Block population                |
| AveOccup   | Average occupants per household |
| Latitude   | Latitude                        |
| Longitude  | Longitude                       |

---

# Model

Algorithm:

* Random Forest Regressor

Training workflow:

1. Load California Housing dataset
2. Split data into training and testing sets
3. Train RandomForestRegressor
4. Evaluate using:

   * Mean Absolute Error (MAE)
   * R² Score
5. Save model using Joblib

Saved files:

```
house_model.joblib
house_features.joblib
```

---

# Project Structure

```
project/
│
├── app.py
├── train_model.py
├── house_model.joblib
├── house_features.joblib
├── requirements.txt
└── README.md
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/yourusername/california-house-price-api.git

cd california-house-price-api
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

```bash
source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Train the Model

```bash
python train_model.py
```

This generates:

```
house_model.joblib
house_features.joblib
```

---

# Run the API

```bash
uvicorn app:app --reload
```

Open

```
http://127.0.0.1:8000
```

Interactive API documentation

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## GET /

Returns API status.

Example response

```json
{
  "message": "California House Prediction API",
  "status": "running",
  "endpoint": "send POST request to /predict"
}
```

---

## GET /health

Returns API health information.

Example response

```json
{
  "status": "running",
  "model": "RandomForestRegressor",
  "features": [
    "MedInc",
    "HouseAge",
    "AveRooms",
    "AveBedrms",
    "Population",
    "AveOccup",
    "Latitude",
    "Longitude"
  ],
  "avg_error": "$39,000"
}
```

---

## POST /predict

Predicts the value of a single house.

Example request

```json
{
  "MedInc": 8.3252,
  "HouseAge": 41,
  "AveRooms": 6.98,
  "AveBedrms": 1.02,
  "Population": 322,
  "AveOccup": 2.56,
  "Latitude": 37.88,
  "Longitude": -122.23
}
```

Example response

```json
{
  "predicted_price": "$452,000",
  "predicted_price_short": "4.52 hundred thousands",
  "confidence_range": "$413,000 to $491,000"
}
```

---

## POST /predict-file

Upload a CSV containing multiple houses.

Required columns

```
MedInc
HouseAge
AveRooms
AveBedrms
Population
AveOccup
Latitude
Longitude
```

Returns a downloadable CSV with an additional prediction column.

---

# Validation

The API validates:

* Positive numeric values
* Latitude between 32 and 42
* Longitude between -125 and -114
* Missing CSV columns
* Empty CSV uploads
* Invalid file types

---

# Evaluation

Metrics used:

* Mean Absolute Error (MAE)
* R² Score

Current average prediction error is approximately:

```
± $39,000
```

---

# Future Improvements

* Model versioning
* Docker support
* Cloud deployment
* Prediction confidence intervals
* Feature importance visualization
* Multiple regression model comparison
* CI/CD pipeline with GitHub Actions
* Automated unit tests
