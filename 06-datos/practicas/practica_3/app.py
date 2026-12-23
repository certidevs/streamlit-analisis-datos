"""Práctica: buscar en el CSV con SQL.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 06-datos/practicas/practica_3/app.py

La app consulta el CSV de ventas con DuckDB, sin cargarlo en pandas y sin
servidor. Lo que se escribe va como parámetro de la consulta.

Comprueba con los datos de Brújula:

- Al abrir, el buscador dice Botas y la tabla trae 3 productos.
- Escribe Mochila y trae 3 productos, con su importe.
- Escribe una coma y no encuentra nada: la consulta sigue funcionando.

La explicación paso a paso está en las lecciones del módulo. La solución está
en soluciones/practica_3/app.py.
"""

from pathlib import Path

import streamlit as st


def carpeta_datos() -> Path:
    """Sube desde esta carpeta hasta encontrar la carpeta datos del repo."""
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No encuentro la carpeta datos: ejecuta datos/descargar.py")


DATOS = carpeta_datos()
RUTA = str(DATOS / "ventas.csv")


def principal() -> None:
    st.title("Buscar productos con SQL")

    # TODO: un campo de texto Buscar, con Botas escrito al abrir.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: la consulta que suma el importe por producto de read_csv de la
    # ruta RUTA, dejando solo los que contienen lo escrito. Pasa el texto como
    # parámetro con un signo de interrogación.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un indicador con el número de productos encontrados y la tabla con
    # el resultado, sin el índice.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
