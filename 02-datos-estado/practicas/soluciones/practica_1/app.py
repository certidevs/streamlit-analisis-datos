"""Solución de la práctica 1: la lista que recuerda.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 02-datos-estado/practicas/soluciones/practica_1/app.py
"""

from pathlib import Path

import pandas as pd
import streamlit as st


def carpeta_datos() -> Path:
    """Sube desde esta carpeta hasta encontrar la carpeta datos del repo."""
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No encuentro la carpeta datos: ejecuta datos/descargar.py")


DATOS = carpeta_datos()

st.title("Productos favoritos")

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ciudades = sorted(ventas["ciudad"].unique())
ciudad = st.selectbox("Ciudad", ciudades)
productos = sorted(ventas[ventas["ciudad"] == ciudad]["producto"].unique())
producto = st.selectbox("Producto", productos)

if "favoritos" not in st.session_state:
    st.session_state.favoritos = []


def marcar(producto):
    st.session_state.favoritos.append(producto)


st.button("Añadir a favoritos", on_click=marcar, args=(producto,))

if st.button("Vaciar"):
    st.session_state.favoritos = []

st.metric("Favoritos", len(st.session_state["favoritos"]))

st.write("Favoritos:", st.session_state["favoritos"])