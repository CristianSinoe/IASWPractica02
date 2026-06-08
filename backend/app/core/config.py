from functools import lru_cache
from pathlib import Path

from pydantic import Field

try:
    from pydantic_settings import BaseSettings, SettingsConfigDict
except ModuleNotFoundError:  # pragma: no cover - fallback for minimal environments
    from pydantic import BaseModel

    class BaseSettings(BaseModel):
        def __init__(self, **data):
            merged_data = {**self._load_from_env(), **data}
            super().__init__(**merged_data)

        @classmethod
        def _load_from_env(cls) -> dict:
            import os

            values = {}
            for field_name in cls.model_fields:
                env_name = field_name.upper()
                if env_name in os.environ:
                    values[field_name] = os.environ[env_name]
            return values

    def SettingsConfigDict(**kwargs):  # type: ignore
        return kwargs

from app.core.constants import PROJECT_ROOT


class Settings(BaseSettings):
    app_name: str = "Energy Forecast Backend"
    app_version: str = "1.0.0"
    api_prefix: str = "/api"
    backend_cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    dataset_dir: Path = Field(default=PROJECT_ROOT / "entrenamiento" / "data")
    dataset_filename: str = "AEP_hourly.csv"
    models_dir: Path = Field(default=PROJECT_ROOT / "entrenamiento" / "models")
    default_unit: str = "MW"
    random_seed: int = 42
    learning_rate: float = 0.001
    hidden_units: int = 64
    dense_units: int = 32
    test_split_ratio: float = 0.2
    sample_rows: int = 5
    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    @property
    def dataset_path(self) -> Path:
        return self.dataset_dir / self.dataset_filename

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.backend_cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
