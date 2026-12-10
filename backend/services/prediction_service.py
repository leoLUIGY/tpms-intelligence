import math

class PredictionService:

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
        return {"status": "pending", "prediction": None, "message": "Dados recebidos e validados com sucesso", "data": data}