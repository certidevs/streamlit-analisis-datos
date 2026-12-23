from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas_semana.csv")
categorias = sorted(ventas["categoria"].unique())

st.title("Los selectores, uno por uno")

algoritmo = st.selectbox("Categoría", categorias, index=categorias.index("Mochilas"))
st.write(f"Elegida: **{algoritmo}**")

canales = st.multiselect(
    "Canales", ["Web", "App", "Tienda"], default=["Web", "Tienda"]
)
if canales:
    st.write(f"Marcados: {', '.join(canales)}")
else:
    st.warning("Marca al menos un canal.")

vista = st.radio(
    "Vista",
    ["Gráfico", "Tabla"],
    horizontal=True,
    captions=["Una gráfica rápida", "La tabla de datos"],
)

estado = st.pills("Estado", ["Abierto", "Cerrado"], default="Abierto")

escala = st.segmented_control(
    "Escala", ["Día", "Semana", "Mes"], default="Semana"
)

st.divider()
st.write(f"Vista: {vista}, estado: {estado}, escala: {escala}")

if vista == "Tabla":
    st.dataframe(ventas.head(20), hide_index=True)
else:
    st.bar_chart(ventas.groupby("categoria")["importe"].sum())
