import math
import joblib
import pandas as pd

from pathlib import Path

class PredictionService:

    MODEL_PATH = (
        Path(__file__).resolve().parent.parent
        / "models"
        / "tpms_model.joblib"
    )

    model = joblib.load(MODEL_PATH)

    @staticmethod
    def validate(data):
        required_fields = [
            "pressure",
            "temperature",
            "speed",
            "duration"
        ]

        for field in required_fields:
            if field not in data:
                raise ValueError(f"Campo obrigatorio: {field}")

            value = data[field]

            if (isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value)):
                raise ValueError(f"O campo {field} deve ser numérico e finito")
            
        if data["pressure"] < 0:
            raise ValueError("A pressão não pode ser negativa")

        if data["speed"] < 0:
            raise ValueError("A velocidade não pode ser negativa")

        if data["duration"] <= 0:
            raise ValueError("A duração deve ser maior do que 0")


    @staticmethod
    def predict(data):
        PredictionService.validate(data)

        input_data = pd.DataFrame([{
            "Pressure": data["pressure"],
            "Temperature": data["temperature"],
            "Speed": data["speed"]
        }])

        prediction = int(PredictionService.model.predict(input_data)[0])

        classification = {
            "Normal" if prediction == 0 else "Anômalo"
        }


        message = (
            "Nenhuma anomalia identificada pelo modelo."
            if prediction == 0
            else "Possível anomalia identificada pelo modelo."
        )

        return {
            "status": "success",
            "prediction": prediction,
            "classification": classification,
            "message": message
        }