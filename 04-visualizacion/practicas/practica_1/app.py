"""Práctica: la evolución y el reparto.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 04-visualizacion/practicas/practica_1/app.py

La app dibuja la evolución del importe por mes y el reparto por categoría, con
los gráficos de Streamlit y un indicador que dice el mejor mes.

Comprueba con los datos de Brújula:

- El indicador dice 51.151 €, el importe del mes con más venta.
- Hay dos gráficos: uno de líneas, con 24 puntos, y otro de barras.
- La barra más alta es Ropa.

La explicación paso a paso está en las lecciones del módulo. La solución está
en soluciones/practica_1/app.py.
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
    st.title("Evolución y reparto")

    # TODO: lee ventas.csv convirtiendo la columna fecha en fecha.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: una columna mes con el mes de cada fila, y el importe por mes.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: el mes con más venta y su importe.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un indicador con el importe del mejor mes.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un gráfico de líneas con el importe por mes.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un gráfico de barras con el importe por categoría, sin apilar.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
