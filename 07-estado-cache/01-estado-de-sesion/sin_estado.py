from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio

# La versión de la lección antes de usar st.session_state: la lista se crea
# vacía en cada ejecución y el producto marcado se pierde al cambiar de ciudad.
ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ciudades = sorted(ventas["ciudad"].unique())

ciudad = st.selectbox("Ciudad", ciudades)
productos = sorted(ventas[ventas["ciudad"] == ciudad]["producto"].unique())
producto = st.selectbox("Producto", productos)

marcados = []
if st.button("Marcar para revisar"):
    marcados.append(producto)

st.write("Para revisar:", marcados)
