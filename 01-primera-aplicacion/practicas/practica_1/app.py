"""Práctica: la semana por canal.

Rellena el código donde pone `raise NotImplementedError`, guarda y ejecuta:

    uv run streamlit run app.py

La app muestra una ciudad cada vez, con las ventas de esa semana, un gráfico
de barras por canal y el número de líneas de venta.

Comprueba con los datos de Brújula:

- Al abrir, Madrid está elegido: el indicador marca 2.449 € y 39 líneas.
- Cambia a Valencia: 1.268 € y 20 líneas, y las barras cambian.

En el curso la explicación paso a paso está en las lecciones del módulo.
La solución está en soluciones/practica_1/app.py.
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
    """TODO: lee el fichero ventas_semana.csv de la carpeta datos."""
    raise NotImplementedError


def principal():
    st.title("Ventas de la semana por canal")

    # TODO: una lista con las ciudades sin repetir y en orden alfabético.
    ciudades = None
    raise NotImplementedError

    # TODO: un desplegable con las ciudades, con Madrid marcado al abrir.
    ciudad = None
    raise NotImplementedError

    # TODO: quédate con las filas de la ciudad elegida.
    de_la_ciudad = None
    raise NotImplementedError

    total = de_la_ciudad["importe"].sum()
    st.metric("Ventas de la ciudad", f"{total:.0f} €")
    st.metric("Líneas de venta", len(de_la_ciudad))

    # TODO: suma el importe de cada canal y dibuja un gráfico de barras.
    raise NotImplementedError


principal()