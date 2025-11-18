from joblib import load
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor

MODEL_PATH = Path(__file__).resolve().parent.parent.parent / "model"

model_pipeline: RandomForestRegressor = load(MODEL_PATH / "xgboost_pipeline.joblib")
