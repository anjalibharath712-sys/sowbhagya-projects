import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler

def load_data(filepath):
    # Placeholder: Load data from CSV or database
    # For demo, create sample data
    data = {
        'VIN': ['VIN001', 'VIN002', 'VIN003', ...],  # Add more
        'model_type': ['C-Class', 'E-Class', ...],
        'vehicle_history': ['new', 'used', 'damaged', ...],
        'part_id': ['P001', 'P002', ...],
        'is_spare': [1, 0, 1, ...]  # 1 for spare, 0 for non-spare
    }
    df = pd.DataFrame(data)
    return df

def preprocess_data(df):
    # Encode categorical variables
    le = LabelEncoder()
    df['model_type_encoded'] = le.fit_transform(df['model_type'])
    df['vehicle_history_encoded'] = le.fit_transform(df['vehicle_history'])
    df['part_id_encoded'] = le.fit_transform(df['part_id'])

    # Features
    features = ['model_type_encoded', 'vehicle_history_encoded', 'part_id_encoded']
    X = df[features]
    y = df['is_spare']

    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, scaler

if __name__ == "__main__":
    df = load_data('data.csv')  # Placeholder
    X, y, scaler = preprocess_data(df)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    # Save processed data or return