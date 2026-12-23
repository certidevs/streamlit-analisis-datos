"""Solución de la práctica 2: las pestañas del detalle.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 05-layout/practicas/soluciones/practica_2/app.py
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
    ventas = pd.read_csv(DATOS / "ventas_semana.csv")

    with st.container(border=True):
        col1, col2 = st.columns(2)
        col1.metric("Ventas de la semana", euros(ventas["importe"].sum()))
        col2.metric("Líneas", len(ventas))

    pestana_ciudad, pestana_canal = st.tabs(["Por ciudad", "Por canal"])

    with pestana_ciudad:
        st.bar_chart(ventas.groupby("ciudad")["importe"].sum())

    with pestana_canal:
        st.bar_chart(ventas.groupby("canal")["importe"].sum())

    with st.expander("Ver el detalle"):
        st.dataframe(ventas, hide_index=True)


principal()
