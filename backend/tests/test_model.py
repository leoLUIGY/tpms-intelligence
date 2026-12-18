from pathlib import Path

import joblib
import pandas as pd

from sklearn.metrics import accuracy_score, f1_score, recall_score

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "tpms_model.joblib"

DATA_PATH = BASE_DIR / "tests" / "data" / "tpms_test_data.csv"


def test_model_performance():

    # Carrega o modelo treinado
    model = joblib.load(MODEL_PATH)

    # Carrega os dados reservados para teste
    dataset = pd.read_csv(DATA_PATH)

    # Separa os atributos e a classe esperada
    X_test = dataset[["Pressure", "Temperature", "Speed"]]
    y_test = dataset["Label"]

    # Realiza as predições
    y_pred = model.predict(X_test)

    # Calcula as métricas
    accuracy = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred, zero_division=0)
    recall = recall_score(y_test, y_pred, zero_division=0)

    print(f"\nAccuracy: {accuracy:.4f}")
    print(f"F1-Score: {f1:.4f}")
    print(f"Recall: {recall:.4f}")

    # Limites mínimos provisórios
    assert accuracy >= 0.90
    assert f1 >= 0.70
    assert recall >= 0.70