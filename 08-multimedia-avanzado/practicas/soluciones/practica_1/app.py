"""Solución de la práctica 1: el progreso y el aviso.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 08-multimedia-avanzado/practicas/soluciones/practica_1/app.py
"""

import time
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
    st.title("Preparar el resumen")

    ventas = pd.read_csv(DATOS / "ventas.csv")
    categorias = sorted(ventas["categoria"].unique())

    if st.button("Preparar el resumen"):
        barra = st.progress(0, text="Empezando")
        for numero, categoria in enumerate(categorias, start=1):
            time.sleep(0.2)
            barra.progress(numero / len(categorias), text=categoria)
        barra.empty()
        st.success(f"Resumen listo: {len(categorias)} categorías.")

    if st.button("Avisar"):
        st.toast("El resumen está preparado.")


principal()
