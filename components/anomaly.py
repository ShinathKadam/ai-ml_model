from sklearn.ensemble import IsolationForest


def detect(vectors):
    if vectors.shape[0] == 0:
        return []
    model = IsolationForest(contamination=0.1, random_state=42)
    preds = model.fit_predict(vectors)
    return preds == -1
