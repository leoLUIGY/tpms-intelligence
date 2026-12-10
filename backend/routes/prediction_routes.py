from flask import Blueprint, request, jsonify
from services.prediction_service import PredictionService

prediction_bp = Blueprint("prediction", __name__)

@prediction_bp.post("/predict")
def predict():
  data = request.get_json(silent=True)

  if not isinstance(data, dict):
    return jsonify({
      "message": "JSON invalido ou não informado."
    }), 400

  try:
    result = PredictionService.predict(data)
    return jsonify(result), 200
  except ValueError as error:
    return jsonify({
      "message": str(error)
    }), 400
