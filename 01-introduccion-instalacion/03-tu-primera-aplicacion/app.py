from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio

ventas = pd.read_csv(DATOS / "ventas_semana.csv")
ciudades = sorted(ventas["ciudad"].unique())

st.title("Ventas de la semana")

ciudad = st.selectbox("Ciudad", ciudades, index=ciudades.index("Madrid"))
de_la_ciudad = ventas[ventas["ciudad"] == ciudad]

total = de_la_ciudad["importe"].sum()
st.metric("Ventas de la ciudad", f"{total:.0f} €")

por_categoria = de_la_ciudad.groupby("categoria")["importe"].sum()
st.bar_chart(por_categoria)
