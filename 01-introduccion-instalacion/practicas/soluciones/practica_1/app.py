"""Solución de la práctica 1: el panel de una ciudad.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 01-introduccion-instalacion/practicas/soluciones/practica_1/app.py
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


def ventas_semana() -> pd.DataFrame:
    return pd.read_csv(DATOS / "ventas_semana.csv")


def euros(valor: float) -> str:
    """Devuelve el importe con separador de miles español, sin céntimos."""
    return f"{valor:,.0f} €".replace(",", ".")


def principal() -> None:
    st.title("Ventas de la semana por ciudad")

    ventas = ventas_semana()
    ciudades = sorted(ventas["ciudad"].unique())

    ciudad = st.selectbox("Ciudad", ciudades, index=ciudades.index("Madrid"))
    de_la_ciudad = ventas[ventas["ciudad"] == ciudad]

    st.metric("Ventas de la ciudad", euros(de_la_ciudad["importe"].sum()))
    st.metric("Líneas vendidas", len(de_la_ciudad))

    st.bar_chart(de_la_ciudad.groupby("canal")["importe"].sum())


principal()
