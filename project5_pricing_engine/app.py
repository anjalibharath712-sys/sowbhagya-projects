from flask import Flask, request, jsonify
from predict import predict_price

app = Flask(__name__)

@app.route('/predict_price', methods=['POST'])
def predict():
    data = request.json
    features = [data['mileage'], data['year'], data['brand_encoded']]
    price = predict_price(features)
    return jsonify({'predicted_price': price})

if __name__ == "__main__":
    app.run(debug=True)