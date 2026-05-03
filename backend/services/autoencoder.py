import numpy as np
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense

def build_autoencoder(input_dim):
    inp = Input(shape=(input_dim,))
    x = Dense(8, activation='relu')(inp)
    x = Dense(4, activation='relu')(x)
    x = Dense(8, activation='relu')(x)
    out = Dense(input_dim, activation='linear')(x)

    model = Model(inp, out)
    model.compile(optimizer='adam', loss='mse')
    return model

def run_autoencoder(X):
    model = build_autoencoder(X.shape[1])

    model.fit(X, X, epochs=10, batch_size=32, verbose=0)

    recon = model.predict(X)
    mse = np.mean((X - recon)**2, axis=1)

    threshold = np.percentile(mse, 90)

    return (mse > threshold).astype(int)