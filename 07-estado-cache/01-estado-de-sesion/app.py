from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ciudades = sorted(ventas["ciudad"].unique())

if "marcados" not in st.session_state:
    st.session_state.marcados = []

ciudad = st.selectbox("Ciudad", ciudades)
productos = sorted(ventas[ventas["ciudad"] == ciudad]["producto"].unique())
producto = st.selectbox("Producto", productos)

if st.button("Marcar para revisar"):
    st.session_state.marcados.append(producto)

st.write("Para revisar:", st.session_state.marcados)
