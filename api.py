from pathlib import Path
from typing import List
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="GetAround Pricing API",
    description="Endpoint REST /predict pour estimer le prix journalier de location",
    version="1.0.0",
)

MODEL_PATH = Path(__file__).resolve().parent / "model" / "pricing_rf.joblib"
bundle = joblib.load(MODEL_PATH)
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