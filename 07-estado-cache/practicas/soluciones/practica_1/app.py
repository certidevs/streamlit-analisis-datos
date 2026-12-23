"""Solución de la práctica 1: la lista que sobrevive.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 07-estado-cache/practicas/soluciones/practica_1/app.py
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


def principal() -> None:
    st.title("Productos para revisar")

    if "marcados" not in st.session_state:
        st.session_state.marcados = []

    ventas = pd.read_csv(DATOS / "ventas.csv")
    ciudades = sorted(ventas["ciudad"].unique())
    ciudad = st.selectbox("Ciudad", ciudades, index=ciudades.index("Madrid"))
    producto = st.selectbox(
        "Producto",
        sorted(ventas[ventas["ciudad"] == ciudad]["producto"].unique()),
    )

    if st.button("Marcar"):
        st.session_state.marcados.append(producto)

    st.caption(f"{len(st.session_state.marcados)} marcados.")

    if st.button("Vaciar"):
        st.session_state.marcados = []

    with st.expander("Ver la lista"):
        for marcado in st.session_state.marcados:
            st.write(marcado)


principal()
