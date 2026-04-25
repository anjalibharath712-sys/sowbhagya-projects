from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
import joblib

def train_model(X, y):
    model = RandomForestClassifier()
    param_grid = {'n_estimators': [50, 100], 'max_depth': [10, 20]}
    grid = GridSearchCV(model, param_grid, cv=5)
    grid.fit(X, y)
    return grid.best_estimator_

if __name__ == "__main__":
    # X, y from data_prep
    model = train_model(X, y)
    joblib.dump(model, 'alert_model.pkl')