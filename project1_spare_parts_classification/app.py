from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

scaler = joblib.load('scaler.pkl')
model = joblib.load('ensemble_model.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    features = [data['model_type_encoded'], data['vehicle_history_encoded'], data['part_id_encoded']]
    features_scaled = scaler.transform([features])
    prediction = model.predict(features_scaled)
    result = 'Spare' if prediction[0] == 1 else 'Non-Spare'
    return jsonify({'prediction': result})

if __name__ == "__main__":
    app.run(debug=True)