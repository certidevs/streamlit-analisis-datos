import json
from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
por_anio = ventas.groupby(ventas["fecha"].dt.year).agg(
    importe=("importe", "sum"), pedidos=("pedido_id", "nunique")
)

st.title("Tabla, métricas y JSON")

st.subheader("Una tabla estática, sin orden ni filtro")
st.table(por_anio.reset_index())

st.subheader("Indicadores con su comparación")
col1, col2 = st.columns(2)
col1.metric(
    "Ventas",
    f"{por_anio.loc[2025, 'importe']:,.0f} €".replace(",", "."),
    f"{(por_anio.loc[2025, 'importe'] / por_anio.loc[2024, 'importe'] - 1) * 100:+.1f} %",
)
col2.metric(
    "Pedidos",
    f"{por_anio.loc[2025, 'pedidos']:,}".replace(",", "."),
    f"{(por_anio.loc[2025, 'pedidos'] / por_anio.loc[2024, 'pedidos'] - 1) * 100:+.1f} %",
    delta_color="normal",
)

st.subheader("Un diccionario, en JSON")
resumen = {
    "anio": 2025,
    "importe": round(float(por_anio.loc[2025, "importe"]), 2),
    "pedidos": int(por_anio.loc[2025, "pedidos"]),
    "categorias": sorted(ventas["categoria"].unique()),
}
st.json(resumen)

st.caption("Lo de dentro de json.dumps sale con tildes y sin escapar las comillas.")
st.code(json.dumps(resumen, ensure_ascii=False, indent=2)[:200] + " ...", language="json")
