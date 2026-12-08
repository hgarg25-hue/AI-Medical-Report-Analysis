import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from src.ml.model_evaluation import predict_with_confidence

def train_model():

    data = {
        "Hemoglobin": [10, 14, 9, 15],
        "WBC": [13000, 7000, 16000, 6000],
        "Glucose": [180, 95, 200, 90],
        "Disease": ["Anemia", "Normal", "Infection", "Normal"]
    }

    df = pd.DataFrame(data)

    X = df[["Hemoglobin", "WBC", "Glucose"]]
    y = df["Disease"]

    model = RandomForestClassifier()
    model.fit(X, y)

   
def load_model():
    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    MODEL_PATH = os.path.join(BASE_DIR, "models", "disease_model.pkl")

    if not os.path.exists(MODEL_PATH):
        return None

    return joblib.load(MODEL_PATH)