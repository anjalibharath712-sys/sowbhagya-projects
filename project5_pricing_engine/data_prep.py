import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_data():
    data = pd.DataFrame({
        'mileage': [10000, 20000, ...],
        'year': [2020, 2019, ...],
        'brand': ['Toyota', 'Honda', ...],
        'price': [20000, 18000, ...]
    })
    return data

def preprocess(data):
    # Encode brand
    data['brand_encoded'] = data['brand'].astype('category').cat.codes
    scaler = StandardScaler()
    data[['mileage', 'year']] = scaler.fit_transform(data[['mileage', 'year']])
    return data, scaler

if __name__ == "__main__":
    data = load_data()
    processed, scaler = preprocess(data)