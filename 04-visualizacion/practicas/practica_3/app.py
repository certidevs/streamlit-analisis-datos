"""Práctica: el gráfico que cambia de columna.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 04-visualizacion/practicas/practica_3/app.py

La app dibuja con Plotly el importe o las unidades de cada categoría, según lo
que elija quien la usa.

Comprueba con los datos de Brújula:

- Al abrir se mide el importe y el caption dice 866.688 €.
- Cambia a unidades: el gráfico cambia y el caption dice 16.688 unidades.
- El gráfico lleva por título Ventas por categoría y por eje lo que se mide.

La explicación paso a paso está en las lecciones del módulo. La solución está
en soluciones/practica_3/app.py.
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


def principal() -> None:
    st.title("Ventas por categoría")

    # TODO: lee ventas.csv y suma por categoría el importe y las unidades.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un control segmentado para elegir la columna, importe o unidades.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un gráfico de barras con Plotly Express de la columna elegida,
    # con su título y su etiqueta de eje.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: dibuja el gráfico en la app y escribe un caption con el total de
    # la columna elegida.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
