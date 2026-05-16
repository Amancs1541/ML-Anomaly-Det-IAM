from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

def build_autoencoder(input_dim):

    model = Sequential([
        Dense(32, activation='relu', input_shape=(input_dim,)),
        Dense(16, activation='relu'),
        Dense(8, activation='relu'),
        Dense(16, activation='relu'),
        Dense(32, activation='relu'),
        Dense(input_dim, activation='sigmoid')
    ])

    model.compile(
        optimizer='adam',
        loss='mse'
    )

    return model