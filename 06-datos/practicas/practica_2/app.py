"""Práctica: el editor con una columna protegida.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 06-datos/practicas/practica_2/app.py

La app deja cambiar el precio del catálogo, pero no el código ni el coste.

Comprueba con los datos de Brújula:

- Al abrir, el caption dice que no hay cambios.
- La columna Código aparece deshabilitada, con su formato de entero.
- Cambia un precio y el caption dice cuántas filas has modificado.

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
    st.title("Cambiar el precio")

    # TODO: lee productos.csv y guárdalo en productos.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: una tabla editable, sin el índice y sin filas nuevas, con el
    # producto_id deshabilitado y en entero, el precio como número con formato
    # de euros y el coste deshabilitado.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: si no hay cambios, un caption que lo diga; si los hay, un aviso con
    # el número de filas modificadas.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
