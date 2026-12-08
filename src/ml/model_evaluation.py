import os
import joblib
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report

def evaluate_model():
    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    MODEL_PATH = os.path.join(BASE_DIR, "models", "disease_model.pkl")

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("ML model not found")

    model = joblib.load(MODEL_PATH)

    test_data = {
        "Hemoglobin": [10, 14],
        "WBC": [13000, 7000],
        "Glucose": [180, 95],
        "Disease": ["Anemia", "Normal"]
    }

    df = pd.DataFrame(test_data)
    X = df[["Hemoglobin", "WBC", "Glucose"]]
    y = df["Disease"]

    y_pred = model.predict(X)

    return accuracy_score(y, y_pred), classification_report(y, y_pred)

def predict_with_confidence(model, input_data):
    prediction = model.predict([input_data])
    probability = model.predict_proba([input_data])

    confidence = max(probability[0]) * 100

    return prediction[0], confidence