import joblib
import numpy as np

def load_models():
    scaler = joblib.load('scaler.pkl')
    model = joblib.load('ensemble_model.pkl')
    return scaler, model

def predict_spare_part(features, scaler, model):
    # features: dict with model_type, vehicle_history, part_id
    # Encode similarly as in preprocessing
    # For simplicity, assume encoded features are passed
    features_scaled = scaler.transform([features])
    prediction = model.predict(features_scaled)
    return 'Spare' if prediction[0] == 1 else 'Non-Spare'

if __name__ == "__main__":
    scaler, model = load_models()
    sample_features = [0, 1, 2]  # Encoded
    result = predict_spare_part(sample_features, scaler, model)
    print(result)