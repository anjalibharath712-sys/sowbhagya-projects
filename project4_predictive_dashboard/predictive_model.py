from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import pandas as pd

def train_model(data):
    # Assume data is pandas df
    X = data[['feature1', 'feature2']]
    y = data['target']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    model = LinearRegression()
    model.fit(X_train, y_train)
    return model

if __name__ == "__main__":
    data = pd.read_csv('processed_data.csv')
    model = train_model(data)