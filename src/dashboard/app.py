from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="GetAround Dashboard", layout="wide")
st.title("GetAround — Analyse des retards & simulation du délai minimum")

# Résolution des chemins des données depuis la racine du dépôt
ROOT_DIR = Path(__file__).resolve().parents[2]
DELAY_PATH = ROOT_DIR / "data" / "raw" / "get_around_delay_analysis.xlsx"
PRICING_PATH = ROOT_DIR / "data" / "raw" / "get_around_pricing_project.csv"


@st.cache_data
def load_data():
  """Charge et prépare les jeux de données (retards et pricing) avec mise en cache."""
  rentals = pd.read_excel(DELAY_PATH, sheet_name="rentals_data")
  ended = rentals[rentals["state"] == "ended"].set_index("rental_id")[
      "delay_at_checkout_in_minutes"
  ]

  # Identification des locations enchaînées et détection des conflits de retard
  chained = rentals[
      rentals["time_delta_with_previous_rental_in_minutes"].notna()
  ].copy()
  chained["prev_delay"] = chained["previous_ended_rental_id"].map(ended)
  chained["problem"] = (
      chained["prev_delay"]
      > chained["time_delta_with_previous_rental_in_minutes"]
  )

  prices = pd.read_csv(PRICING_PATH)
  if "Unnamed: 0" in prices.columns:
    prices = prices.drop(columns=["Unnamed: 0"])
  return rentals, chained, prices


rentals, chained, prices = load_data()

# Paramètres interactifs pour le Product Manager dans la barre latérale
scope = st.sidebar.selectbox("Périmètre (scope)", ["all", "connect"])
threshold = st.sidebar.slider(
    "Délai minimum entre deux locations (minutes)", 0, 180, 60, step=15
)

# Filtrage selon le périmètre et calcul des indicateurs pour le seuil choisi
df_s = chained if scope == "all" else chained[chained["checkin_type"] == "connect"]
n_prob = int(df_s["problem"].fillna(False).sum())
aff = int((df_s["time_delta_with_previous_rental_in_minutes"] < threshold).sum())
sol = int(
    (
        df_s["problem"].fillna(False)
        & (df_s["time_delta_with_previous_rental_in_minutes"] < threshold)
    ).sum()
)

# Affichage des 4 KPIs principaux en haut de page
c1, c2, c3, c4 = st.columns(4)
c1.metric("Locations affectées", f"{aff:,}")
c2.metric("Part activité totale affectée (proxy revenus)", f"{aff / len(rentals) * 100:.2f} %")
c3.metric("Cas problématiques initiaux", f"{n_prob:,}")
c4.metric(
    "Cas problématiques résolus",
    f"{sol:,}",
    f"{sol / n_prob * 100:.1f} %" if n_prob else "0 %",
)

# Calcul de la courbe comparative sur les seuils de référence
thresholds = [15, 30, 60, 120, 180]
rows = []
for t in thresholds:
  a = (df_s["time_delta_with_previous_rental_in_minutes"] < t).sum()
  s = (
      df_s["problem"].fillna(False)
      & (df_s["time_delta_with_previous_rental_in_minutes"] < t)
  ).sum()
  rows.append({
      "Seuil (min)": t,
      "% Activité totale affectée": round(a / len(rentals) * 100, 2),
      "% Cas résolus": round(s / n_prob * 100, 1) if n_prob else 0.0,
  })

st.subheader(f"Compromis impact / résolution — périmètre : {scope}")
st.line_chart(pd.DataFrame(rows).set_index("Seuil (min)"))

# Rappel synthétique du dataset de pricing
st.subheader("Aperçu dataset pricing")
p1, p2, p3 = st.columns(3)
p1.metric("Véhicules", f"{len(prices):,}")
p2.metric("Prix moyen / jour", f"{prices['rental_price_per_day'].mean():.2f}")
p3.metric("Prix médian / jour", f"{prices['rental_price_per_day'].median():.2f}")