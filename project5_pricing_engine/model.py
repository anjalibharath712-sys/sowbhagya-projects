from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import joblib

def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    model = LinearRegression()
    model.fit(X_train, y_train)
    return model

if __name__ == "__main__":
    # From data_prep
    X = processed[['mileage', 'year', 'brand_encoded']]
    y = processed['price']
    model = train_model(X, y)
    joblib.dump(model, 'pricing_model.pkl')