"""Práctica: la figura de Matplotlib.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 04-visualizacion/practicas/practica_2/app.py

La app dibuja un gráfico de barras horizontales con Matplotlib y lo muestra en
la app con st.pyplot.

Comprueba con los datos de Brújula:

- Hay una figura en la página y un caption que dice cuántas barras hay.
- La figura lleva por título Ventas por categoría y por eje el importe en
  miles de euros.
- Cada barra lleva su número escrito al lado.

La explicación paso a paso está en las lecciones del módulo. La solución está
en soluciones/practica_2/app.py.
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
    st.title("Ventas por categoría, en una figura")

    # TODO: lee ventas.csv y suma el importe por categoría, de menor a mayor.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: crea una figura de 8 por 4 pulgadas con sus ejes.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: dibuja barras horizontales con las categorías y el importe en
    # miles de euros, y escribe el número de cada barra al lado.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: pon el título Ventas por categoría y el eje Importe (miles de €).
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: muestra la figura en la app, libera la memoria y escribe un caption
    # con el número de barras.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
