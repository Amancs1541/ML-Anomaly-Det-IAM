from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor


def train_models(X):

    print("Training Isolation Forest...")

    iforest = IsolationForest(
        contamination=0.05,
        random_state=42,
        n_estimators=25
    )

    print("Isolation Forest ready")

    print("Preparing LOF...")

    lof = LocalOutlierFactor(
        contamination=0.05,
        n_neighbors=20
    )

    print("LOF ready")

    return iforest, lof