from app.core.config import Settings
from app.domain.enums import ModelType


class KerasModelFactory:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def create(self, model_type: ModelType, window_size: int):
        if model_type == ModelType.RNN:
            return self._build_simple_rnn(window_size)
        if model_type == ModelType.LSTM:
            return self._build_lstm(window_size)
        raise ValueError(f"Unsupported model type: {model_type}")

    def _build_simple_rnn(self, window_size: int):
        from tensorflow.keras import Sequential
        from tensorflow.keras.layers import Dense, Input, SimpleRNN

        model = Sequential(
            [
                Input(shape=(window_size, 1)),
                SimpleRNN(self._settings.hidden_units, activation="tanh"),
                Dense(self._settings.dense_units, activation="relu"),
                Dense(1),
            ]
        )
        return self._compile(model)

    def _build_lstm(self, window_size: int):
        from tensorflow.keras import Sequential
        from tensorflow.keras.layers import LSTM, Dense, Input

        model = Sequential(
            [
                Input(shape=(window_size, 1)),
                LSTM(self._settings.hidden_units, activation="tanh"),
                Dense(self._settings.dense_units, activation="relu"),
                Dense(1),
            ]
        )
        return self._compile(model)

    def _compile(self, model):
        from tensorflow.keras.optimizers import Adam

        model.compile(
            optimizer=Adam(learning_rate=self._settings.learning_rate),
            loss="mse",
            metrics=["mae"],
        )
        return model
