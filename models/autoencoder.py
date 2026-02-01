import tensorflow as tf
from tensorflow.keras import layers

def build_autoencoder(input_dim):
    model = tf.keras.Sequential([
        layers.Dense(32, activation="relu", input_shape=(input_dim,)),
        layers.Dense(16, activation="relu"),
        layers.Dense(32, activation="relu"),
        layers.Dense(input_dim)
    ])
    model.compile(optimizer="adam", loss="mse")
    return model