from sklearn.ensemble import VotingClassifier
import joblib

def create_ensemble(models):
    ensemble = VotingClassifier(estimators=models, voting='hard')
    return ensemble

def train_ensemble(ensemble, X_train, y_train):
    ensemble.fit(X_train, y_train)
    return ensemble

if __name__ == "__main__":
    # Load individual models
    dt = joblib.load('decision_tree.pkl')
    rf = joblib.load('random_forest.pkl')
    gb = joblib.load('gradient_boosting.pkl')
    nn = joblib.load('neural_network.pkl')

    models = [('dt', dt), ('rf', rf), ('gb', gb), ('nn', nn)]
    ensemble = create_ensemble(models)
    ensemble = train_ensemble(ensemble, X_train, y_train)
    joblib.dump(ensemble, 'ensemble_model.pkl')