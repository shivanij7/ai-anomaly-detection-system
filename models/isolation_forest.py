from sklearn.ensemble import IsolationForest

def train_isolation_forest(X):
    model = IsolationForest(
        n_estimators=200,
        contamination=0.02,
        random_state=42
    )
    model.fit(X)
    return model