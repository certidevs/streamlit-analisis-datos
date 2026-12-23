from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

st.title("Buscar en las ventas")

busqueda = st.text_input("Producto", placeholder="Escribe para filtrar")
comentario = st.text_area("Nota para el equipo", height=80, max_chars=200)
importe_minimo = st.number_input(
    "Importe mínimo por línea", min_value=0.0, max_value=500.0, value=0.0, step=5.0
)
desde = st.date_input("Desde", value=date(2024, 1, 1), min_value=date(2024, 1, 1))

filtro = ventas["fecha"].dt.date >= desde
if busqueda.strip():
    filtro &= ventas["producto"].str.contains(busqueda.strip(), case=False, na=False)
filtro &= ventas["importe"] >= importe_minimo
datos = ventas[filtro]

if len(datos) == 0:
    st.warning("Ninguna línea cumple la búsqueda. Baja el importe mínimo.")
    st.stop()

st.write(f"{len(datos)} líneas, {datos['pedido_id'].nunique()} pedidos.")
st.dataframe(
    datos[["fecha", "producto", "canal", "importe"]].head(100), hide_index=True
)

if comentario.strip():
    st.caption(f"Tu nota tiene {len(comentario)} caracteres.")
