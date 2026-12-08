from pathlib import Path
import gradio as gr
import joblib
import pandas as pd

try:
  import spaces
except ImportError:
  spaces = None


def gpu_if_available(func):
  """Applique @spaces.GPU uniquement sur un environnement Hugging Face ZeroGPU."""
  if spaces is not None:
    return spaces.GPU(func)
  return func


# Chargement du modèle et de l'ordre des colonnes
MODEL_PATH = (
    Path(__file__).resolve().parent / "src" / "model" / "pricing_rf.joblib"
)
bundle = joblib.load(MODEL_PATH)
model = bundle["model"]
feature_cols = bundle["columns"]


@gpu_if_available
def predict_price(raw_values: str):
  """Reçoit une chaîne de valeurs séparées par des virgules et prédit le prix."""
  vals = [float(x.strip()) for x in raw_values.split(",") if x.strip() != ""]
  if len(vals) != len(feature_cols):
    return (
        f"Erreur : attendu {len(feature_cols)} valeurs, reçu {len(vals)}."
    )
  df_enc = pd.DataFrame([vals], columns=feature_cols)
  pred = round(float(model.predict(df_enc)[0]), 2)
  return f"Prix journalier estimé : {pred}"


example_input = ", ".join(["0"] * len(feature_cols))

with gr.Blocks(title="GetAround Pricing") as demo:
  gr.Markdown("# GetAround — Estimation du prix journalier")
  gr.Markdown(
      f"Saisis {len(feature_cols)} valeurs numériques séparées par des virgules"
      " correspondant aux variables encodées du modèle."
  )
  inp = gr.Textbox(
      label="Variables encodées",
      value=example_input,
      lines=3,
  )
  out = gr.Textbox(label="Résultat")
  btn = gr.Button("Prédire")
  btn.click(fn=predict_price, inputs=inp, outputs=out)

demo.launch()