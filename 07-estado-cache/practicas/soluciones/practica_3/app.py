"""Solución de la práctica 3: la caché que se nota.

Ejecuta la misma app que practica_3/app.py, con los TODO resueltos:

    uv run streamlit run 07-estado-cache/practicas/soluciones/practica_3/app.py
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
def cargar(anio: int):
    """Lee el fichero una vez por año y devuelve su hora de lectura."""
    time.sleep(1)
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    return ventas[ventas["fecha"].dt.year == anio], datetime.now()


def principal() -> None:
    st.title("Cuándo se lee el fichero")

    anio = st.selectbox("Año", [2025, 2024])
    datos, leido = cargar(anio)

    st.metric("Líneas", f"{len(datos):,}".replace(",", "."))
    st.caption(f"Leído a las {leido:%H:%M:%S}")

    if st.button("Vaciar la caché"):
        st.cache_data.clear()
        st.success("Caché vacía.")


principal()
