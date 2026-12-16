"""Solución de la práctica 1: la semana por canal.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 01-primera-aplicacion/practicas/soluciones/practica_1/app.py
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


def ventas_de_la_semana() -> pd.DataFrame:
    return pd.read_csv(DATOS / "ventas_semana.csv")


def principal():
    st.title("Ventas de la semana por canal")

    ventas = ventas_de_la_semana()
    ciudades = sorted(ventas["ciudad"].unique())

    ciudad = st.selectbox("Ciudad", ciudades, index=ciudades.index("Madrid"))
    de_la_ciudad = ventas[ventas["ciudad"] == ciudad]

    total = de_la_ciudad["importe"].sum()
    st.metric("Ventas de la ciudad", f"{total:.0f} €")
    st.metric("Líneas de venta", len(de_la_ciudad))

    por_canal = de_la_ciudad.groupby("canal")["importe"].sum()
    st.bar_chart(por_canal)


principal()