"""Solución de la práctica 1: el botón que recuerda.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 03-widgets-entrada/practicas/soluciones/practica_1/app.py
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


def euros(valor: float) -> str:
    """Devuelve el importe con separador de miles español, sin céntimos."""
    return f"{valor:,.0f} €".replace(",", ".")


def principal() -> None:
    st.title("Ventas de la semana")

    if "datos" not in st.session_state:
        st.session_state.datos = None
    if "calcular" not in st.session_state:
        st.session_state.calcular = False

    if st.button("Cargar los datos"):
        st.session_state.datos = pd.read_csv(DATOS / "ventas_semana.csv")
        st.session_state.calcular = False

    ventas = st.session_state.datos
    ciudades = sorted(ventas["ciudad"].unique()) if ventas is not None else []
    indice = ciudades.index("Madrid") if "Madrid" in ciudades else 0
    ciudad = st.selectbox("Ciudad", ciudades, index=indice)

    if st.button("Calcular el total", disabled=ventas is None):
        st.session_state.calcular = True

    if ventas is None:
        st.info("Carga los datos para poder calcular.")
    elif st.session_state.calcular:
        de_la_ciudad = ventas[ventas["ciudad"] == ciudad]
        st.metric("Ventas de la ciudad", euros(de_la_ciudad["importe"].sum()))
        st.metric("Líneas", len(de_la_ciudad))


principal()
