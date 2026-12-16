"""Solución de la práctica 2: un filtro con aviso.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 03-entregar-aplicacion/practicas/soluciones/practica_2/app.py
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

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

ciudades = st.sidebar.multiselect(
    "Ciudades",
    sorted(ventas["ciudad"].unique()),
    default=sorted(ventas["ciudad"].unique()),
)

if not ciudades:
    st.info("Elige al menos una ciudad.")
    st.stop()

datos = ventas[ventas["ciudad"].isin(ciudades)]

col1, col2 = st.columns(2)
col1.metric("Ventas", f"{datos['importe'].sum():,.0f} €".replace(",", "."))
col2.metric("Pedidos", f"{datos['pedido_id'].nunique():,}".replace(",", "."))

st.title("Ventas por ciudad")