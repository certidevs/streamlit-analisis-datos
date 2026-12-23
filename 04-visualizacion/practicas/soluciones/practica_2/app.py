"""Solución de la práctica 2: la figura de Matplotlib.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 04-visualizacion/practicas/soluciones/practica_2/app.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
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
    st.title("Ventas por categoría, en una figura")

    ventas = pd.read_csv(DATOS / "ventas.csv")
    por_categoria = ventas.groupby("categoria")["importe"].sum().sort_values() / 1000

    fig, ax = plt.subplots(figsize=(8, 4))
    barras = ax.barh(por_categoria.index, por_categoria.values, color="#1F77B4")
    ax.bar_label(barras, fmt="%.0f", padding=3)
    ax.set_title("Ventas por categoría")
    ax.set_xlabel("Importe (miles de €)")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    st.pyplot(fig)
    plt.close(fig)

    st.caption(f"{len(por_categoria)} barras, una por categoría.")


principal()
