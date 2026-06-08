from pathlib import Path

DATETIME_COLUMN = "Datetime"
TARGET_COLUMN = "AEP_MW"
DEFAULT_UNIT = "MW"
TIMESTAMP_FORMAT = "%Y%m%d%H%M%S"
MODEL_FILENAME_TEMPLATE = "{model_type}_ws{window_size}_{timestamp}.keras"
SCALER_FILENAME_TEMPLATE = "{model_type}_ws{window_size}_{timestamp}.pkl"
METADATA_FILENAME_TEMPLATE = "{model_type}_ws{window_size}_{timestamp}.json"
BACKEND_DIR = Path(__file__).resolve().parents[2]
PROJECT_ROOT = BACKEND_DIR.parent
