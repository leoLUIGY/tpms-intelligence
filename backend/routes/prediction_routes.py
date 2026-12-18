from flask import Blueprint, request, jsonify, current_app
from services.prediction_service import PredictionService

prediction_bp = Blueprint("prediction", __name__)

@prediction_bp.post("/predict")
def predict():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "message": "JSON inválido ou não informado."
        }), 400

    try:
        print("Dados recebidos:", data)

        result = PredictionService.predict(data)

        print("Resultado do modelo:", result)

        return jsonify(result), 200

    except ValueError as error:
        print("Erro de validação:", str(error))

        return jsonify({
            "message": str(error)
        }), 400

    except Exception:
        current_app.logger.exception("Erro ao executar a predição")

        return jsonify({
            "message": "Não foi possível realizar a análise."
        }), 500
