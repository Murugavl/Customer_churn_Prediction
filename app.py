from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "churn_model.joblib"

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)


def load_model():
    if not MODEL_PATH.exists():
        raise RuntimeError(
            f"Model artifact not found at {MODEL_PATH}. Run python train_model.py first."
        )
    return joblib.load(MODEL_PATH)


MODEL_ARTIFACT = load_model()
MODEL = MODEL_ARTIFACT["pipeline"]
FEATURE_NAMES = MODEL_ARTIFACT["feature_names"]
DECISION_THRESHOLD = float(MODEL_ARTIFACT["decision_threshold"])

FIELD_DEFAULTS = {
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
    "CustServ Calls": 1,
}


def normalize_payload(payload):
    normalized = {}
    for name in FEATURE_NAMES:
        if name not in payload:
            raise ValueError(f"Missing required field: {name}")
        value = payload[name]
        if name in {"Int'l Plan", "VMail Plan"}:
            normalized[name] = int(str(value).strip().lower() in {"1", "yes", "true"})
        else:
            normalized[name] = float(value)
    return normalized


@app.get("/")
def index():
    return render_template("index.html", defaults=FIELD_DEFAULTS)


@app.get("/health")
def health():
    return jsonify({"status": "healthy", "model": MODEL_PATH.name})


@app.post("/api/predict")
def predict_api():
    payload = request.get_json(silent=True)
    if payload is None:
        payload = request.form.to_dict()

    try:
        normalized = normalize_payload(payload)
        frame = pd.DataFrame([normalized], columns=FEATURE_NAMES)
        probability = float(MODEL.predict_proba(frame)[0][1])
        predicted = int(probability >= DECISION_THRESHOLD)
        return jsonify(
            {
                "prediction": predicted,
                "label": "Likely to churn" if predicted else "Likely to stay",
                "churn_probability": probability,
                "stay_probability": 1.0 - probability,
                "threshold": DECISION_THRESHOLD,
            }
        )
    except (TypeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
