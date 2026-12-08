from pathlib import Path
from typing import List
import zipfile
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="GetAround Pricing API",
    description="Endpoint REST /predict pour estimer le prix journalier de location",
    version="1.0.0",
)

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "pricing_rf.joblib"
ZIP_PATH = BASE_DIR / "model" / "pricing_rf.zip"


def find_model_file() -> Path | None:
  candidates = [
      MODEL_PATH,
      BASE_DIR / "pricing_rf.joblib",
      BASE_DIR / "src" / "model" / "pricing_rf.joblib",
  ]
  for candidate in candidates:
    if candidate.exists():
      return candidate
  for joblib_file in BASE_DIR.rglob("*.joblib"):
    return joblib_file
  return None


def find_zip_archive() -> Path | None:
  candidates = [
      ZIP_PATH,
      BASE_DIR / "pricing_rf.zip",
      BASE_DIR / "src" / "model" / "pricing_rf.zip",
  ]
  for candidate in candidates:
    if candidate.exists():
      return candidate
  for zip_file in BASE_DIR.rglob("*.zip"):
    return zip_file
  return None


def load_model_bundle():
  model_file = find_model_file()
  if model_file is None:
    archive = find_zip_archive()
    if archive is None:
      raise FileNotFoundError(
          f"Ni le modèle ({MODEL_PATH}) ni aucune archive .zip n'ont été"
          " trouvés dans le dépôt."
      )
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive, "r") as zf:
      zf.extractall(MODEL_PATH.parent)
    model_file = find_model_file()
    if model_file is None:
      raise FileNotFoundError(
          "Archive extraite mais aucun fichier .joblib trouvé."
      )
  return joblib.load(model_file)


bundle = load_model_bundle()
model = bundle["model"]
feature_cols = bundle["columns"]


class PredictRequest(BaseModel):
  input: List[List[float]]


class PredictResponse(BaseModel):
  prediction: List[float]


@app.get("/")
def root():
  return {
      "status": "ok",
      "expected_features": len(feature_cols),
      "docs": "/docs",
      "predict": "/predict",
  }


@app.post("/predict", response_model=PredictResponse)
def predict(payload: PredictRequest):
  if not payload.input:
    raise HTTPException(status_code=422, detail="La liste 'input' est vide.")

  for idx, row in enumerate(payload.input):
    if len(row) != len(feature_cols):
      raise HTTPException(
          status_code=422,
          detail=(
              f"Ligne {idx} : attendu {len(feature_cols)} valeurs, "
              f"reçu {len(row)}."
          ),
      )

  df = pd.DataFrame(payload.input, columns=feature_cols)
  preds = [round(float(val), 2) for val in model.predict(df)]
  return {"prediction": preds}