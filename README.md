# Customer Churn Prediction

A Flask web application that predicts customer churn from telecom account and usage features.

## Technology

- Python 3.11
- Flask
- Gunicorn
- scikit-learn
- pandas and NumPy
- HTML, CSS, and Tailwind CSS
- Docker

## Project structure

```text
dataset/churn.csv       Source dataset
templates/index.html    Tailwind CSS web interface
static/styles.css       Supporting CSS
app.py                  Flask application and prediction API
train_model.py          Reproducible model training script
churn_model.joblib      Trained scikit-learn pipeline
Dockerfile              Production container definition
.dockerignore           Docker build exclusions
tests/test_app.py       Flask endpoint tests
```

## Local setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python train_model.py
python -m flask --app app run --host 0.0.0.0 --port 5000
```

Open `http://localhost:5000`.

## Run on Windows

Gunicorn does not support Windows. Use Waitress for native Windows runs:

```powershell
python -m flask --app app run --host 0.0.0.0 --port 5000
```

For a production-style local run:

```powershell
waitress-serve --listen=0.0.0.0:5000 app:app
```

Gunicorn is used only by the Linux Docker container.

## Prediction API

`POST /api/predict`

```json
{
  "Account Length": 101,
  "Int'l Plan": 0,
  "VMail Plan": 0,
  "VMail Message": 8,
  "Day Mins": 179.8,
  "Eve Mins": 201.0,
  "Night Mins": 200.9,
  "Intl Mins": 10.2,
  "Intl Calls": 4,
  "Intl Charge": 2.76,
  "CustServ Calls": 1
}
```

Use `1` or `yes` for a plan and `0` or `no` otherwise.

## Docker

Build the image:

```powershell
docker build -t customer-churn-prediction .
```

Run the container:

```powershell
docker run --rm -p 5000:5000 customer-churn-prediction
```

Open `http://localhost:5000`. The container exposes `GET /health` for health checks.

## Tests

```powershell
python -m unittest discover -s tests -v
```

## Model

The training script creates a Pipeline that standardizes the 11 numeric/encoded features and applies Logistic Regression with class balancing. The pipeline and feature contract are saved together in `churn_model.joblib`, preventing preprocessing from diverging between training and prediction.

## Legacy notebook

The notebook under `notebook/` is retained as an exploratory legacy artifact. The reproducible application model is created by `train_model.py` from `dataset/churn.csv`.
