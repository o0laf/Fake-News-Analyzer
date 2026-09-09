from tensorflow import keras
from tensorflow.keras import layers

VOCAB_SIZE = 20000
EMBEDDING_DIM = 128
MAX_SEQUENCE_LENGTH = 300
LSTM_UNITS = 64


def build_model(
    vocab_size: int = VOCAB_SIZE,
    embedding_dim: int = EMBEDDING_DIM,
    max_length: int = MAX_SEQUENCE_LENGTH,
    lstm_units: int = LSTM_UNITS,
) -> keras.Model:
    model = keras.Sequential(
        [
            layers.Input(shape=(max_length,)),
            layers.Embedding(input_dim=vocab_size, output_dim=embedding_dim),
            layers.Bidirectional(layers.LSTM(lstm_units)),
            layers.Dropout(0.5),
            layers.Dense(32, activation="relu"),
            layers.Dropout(0.3),
            layers.Dense(1, activation="sigmoid"),
        ]
    )

    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=1e-3),
        loss="binary_crossentropy",
        metrics=["accuracy"],
    )
    return model


if __name__ == "__main__":
    modelo = build_model()
    modelo.summary()