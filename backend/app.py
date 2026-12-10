from flask import Flask, jsonify
from flask_cors import CORS
from routes.prediction_routes import prediction_bp

def create_app():
  app = Flask(__name__)

  CORS(app, resources={
    r"/api/*": {
        "origins": [
          "http://localhost:5500",
          "http://127.0.0.1:5500"
        ]
    }
  })

  app.register_blueprint(prediction_bp, url_prefix="/api")
  @app.get("/api/health")
  def health():
    return jsonify({
      "status": "online",
      "message": "TPMS Intelligence API"
    })

  return app

app = create_app()

if __name__ == "__main__":
  app.run(port=5000)
