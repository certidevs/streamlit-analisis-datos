from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
canales = sorted(ventas["canal"].unique())

with st.form("filtro"):
    canal = st.selectbox("Canal", canales)
    st.form_submit_button("Aplicar")

pedidos = ventas[ventas["canal"] == canal]
st.metric(f"Líneas de venta en {canal}", len(pedidos))