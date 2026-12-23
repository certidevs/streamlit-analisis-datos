"""Práctica: el catálogo con su formato.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 06-datos/practicas/practica_1/app.py

La app muestra el catálogo de Brújula con el precio y el coste formateados y un
filtro por categoría.

Comprueba con los datos de Brújula:

- Al abrir hay 36 filas, una por producto.
- El desplegable empieza en Todas y deja las 36 filas.
- Elige Mochilas: deja 5 filas.
- Con Mochilas y el buscador Peñalara: deja 2 filas.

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


def principal() -> None:
    st.title("Catálogo de Brújula")

    # TODO: lee productos.csv y guárdalo en catalogo.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un desplegable con Todas y las categorías, con Todas marcado al abrir.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un campo de texto para buscar por nombre.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: la máscara que deja las filas de la categoría elegida y las que
    # contienen lo escrito en el nombre, sin distinguir mayúsculas.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: la tabla, sin el índice, con el precio y el coste como columnas de
    # número con formato de euros y el nombre de columna medium.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un caption con el número de filas que quedan.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
