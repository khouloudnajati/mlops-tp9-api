from flask import Flask, request, jsonify
import joblib
import pandas as pd
from pathlib import Path

app = Flask(__name__)

model_path = Path(__file__).parent / "models" / "model.pkl"
model = joblib.load(model_path)

@app.route("/", methods=["GET"])
def accueil():
    return jsonify({"message": "API Flask opérationnelle"})

@app.route("/predict", methods=["POST"])
def predict():
    transaction = request.get_json()
    data = pd.DataFrame([transaction])

    prediction = int(model.predict(data)[0])
    probabilite = float(model.predict_proba(data)[0][1])

    return jsonify({
        "prediction": prediction,
        "probabilite_fraude": round(probabilite, 4)
    })

if __name__ == "__main__":
    app.run(port=5000)