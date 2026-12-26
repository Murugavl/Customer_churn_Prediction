import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "dataset" / "churn.csv"
MODEL_PATH = BASE_DIR / "churn_model.joblib"

FEATURE_NAMES = [
    "Account Length",
    "Int'l Plan",
    "VMail Plan",
    "VMail Message",
    "Day Mins",
    "Eve Mins",
    "Night Mins",
    "Intl Mins",
    "Intl Calls",
    "Intl Charge",
    "CustServ Calls",
]


def load_training_data():
    frame = pd.read_csv(DATA_PATH)
    missing = set(FEATURE_NAMES + ["Churn?"]) - set(frame.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    data = frame[FEATURE_NAMES].copy()
    data["Int'l Plan"] = data["Int'l Plan"].str.strip().str.lower().eq("yes").astype(int)
    data["VMail Plan"] = data["VMail Plan"].str.strip().str.lower().eq("yes").astype(int)

    target = frame["Churn?"].astype(str).str.strip().str.lower().eq("true.")
    return data, target.astype(int)


def main():
    X, y = load_training_data()
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    pipeline = Pipeline(
        [
            ("scaler", StandardScaler()),
            (
                "classifier",
                LogisticRegression(
                    C=0.1,
                    class_weight="balanced",
                    max_iter=1000,
                    random_state=42,
                ),
            ),
        ]
    )
    pipeline.fit(X_train, y_train)

    probabilities = pipeline.predict_proba(X_test)[:, 1]
    threshold = 0.50
    predictions = (probabilities >= threshold).astype(int)

    artifact = {
        "pipeline": pipeline,
        "feature_names": FEATURE_NAMES,
        "decision_threshold": threshold,
        "training_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
    }
    joblib.dump(artifact, MODEL_PATH)

    print(classification_report(y_test, predictions, target_names=["Stay", "Churn"]))
    print("Confusion matrix:")
    print(json.dumps(confusion_matrix(y_test, predictions).tolist()))
    print(f"Saved model to {MODEL_PATH}")


if __name__ == "__main__":
    main()
