"""Solución de la práctica 1: el panel en dos columnas.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 05-layout/practicas/soluciones/practica_1/app.py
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
    ventas = pd.read_csv(DATOS / "ventas.csv")

    col_filtros, col_resultado = st.columns([1, 3], vertical_alignment="top")

    with col_filtros:
        ciudades = st.multiselect(
            "Ciudades",
            sorted(ventas["ciudad"].unique()),
            default=["Madrid"],
        )

    if not ciudades:
        st.warning("Marca al menos una ciudad.")
        st.stop()

    datos = ventas[ventas["ciudad"].isin(ciudades)]

    with col_resultado:
        st.title("Ventas por ciudad")
        col_uno, col_dos = st.columns(2)
        col_uno.metric("Ventas", euros(datos["importe"].sum()))
        col_dos.metric("Líneas", f"{len(datos):,}".replace(",", "."))
        st.bar_chart(datos.groupby("canal")["importe"].sum())


principal()
