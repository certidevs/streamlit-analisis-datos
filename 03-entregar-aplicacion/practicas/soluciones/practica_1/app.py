"""Solución de la práctica 1: el error que se entiende.

Ejecuta la misma app que practica_1/app.py, con el TODO resuelto:

    uv run streamlit run 03-entregar-aplicacion/practicas/soluciones/practica_1/app.py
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

try:
    datos = pd.read_csv(DATOS / "no_existe.csv")
except FileNotFoundError:
    st.error(
        "Falta el fichero no_existe.csv. "
        "Descarga los datos con datos/descargar.py y recarga la página."
    )
    st.stop()

st.title("Clientes por ciudad")
st.dataframe(datos)