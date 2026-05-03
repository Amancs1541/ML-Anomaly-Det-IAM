from sklearn.ensemble import IsolationForest
from sklearn.svm import OneClassSVM
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler
from services.autoencoder import run_autoencoder

def run_all_models(df):
    X = df[['login_count', 'failed_count', 'hour', 'unusual_time']].fillna(0)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Isolation Forest
    iso = IsolationForest(contamination=0.1)
    df['iso'] = iso.fit_predict(X_scaled)

    # One-Class SVM
    svm = OneClassSVM(nu=0.1)
    df['svm'] = svm.fit_predict(X_scaled)

    # LOF
    lof = LocalOutlierFactor(n_neighbors=20)
    df['lof'] = lof.fit_predict(X_scaled)

    # Autoencoder
    df['ae'] = run_autoencoder(X_scaled)

    df['anomaly'] = (
        (df['iso'] == -1) |
        (df['svm'] == -1) |
        (df['lof'] == -1) |
        (df['ae'] == 1)
    ).astype(int)

    return df