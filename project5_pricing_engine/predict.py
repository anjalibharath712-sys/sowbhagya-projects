import joblib

def predict_price(features):
    model = joblib.load('pricing_model.pkl')
    scaler = joblib.load('scaler.pkl')
    features_scaled = scaler.transform([features[:2]])  # mileage, year
    full_features = features_scaled + [features[2]]  # + brand
    price = model.predict([full_features])
    return price[0]

if __name__ == "__main__":
    price = predict_price([15000, 2018, 1])
    print(price)