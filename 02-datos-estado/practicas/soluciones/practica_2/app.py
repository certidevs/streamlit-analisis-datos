"""Solución de la práctica 2: la hora de la lectura.

Ejecuta la misma app que practica_2/app.py, con el TODO resuelto:

    uv run streamlit run 02-datos-estado/practicas/soluciones/practica_2/app.py
"""

import time
from datetime import datetime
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


@st.cache_data
def cargar_ventas(anio):
    time.sleep(1)
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    leido = datetime.now().strftime("%H:%M:%S")
    return ventas[ventas["fecha"].dt.year == anio], leido


anio = st.selectbox("Año", [2024, 2025])
ventas, leido = cargar_ventas(anio)

st.title("Ventas de Brújula")
st.metric("Líneas de venta", len(ventas))
st.caption(f"Datos leídos a las {leido}")