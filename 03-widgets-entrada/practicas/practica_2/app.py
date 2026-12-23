"""Práctica: el buscador de productos.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 03-widgets-entrada/practicas/practica_2/app.py

La app busca en el catálogo de Brújula por nombre y por precio mínimo, y avisa
cuando la combinación no deja ni un producto.

Comprueba con los datos de Brújula:

- Al abrir hay 36 productos y el precio mínimo está en 0.
- Escribe Mochila en el buscador: quedan 3 productos.
- Con Mochila y un precio mínimo de 100, queda 1: Mochila Almanzor 60 L.
- Con un precio mínimo de 500 sale el aviso de que no hay productos.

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
    st.title("Buscador de productos")

    # TODO: lee productos.csv y guárdalo en catalogo.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un campo de texto Buscar con el aviso "Escribe para filtrar".
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un número con rango de 0 a 500, valor inicial 0 y paso de 10.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: quédate con los productos cuyo nombre contenga lo escrito, sin
    # distinguir mayúsculas, y con precio mayor o igual al mínimo.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: si no queda ninguno, un aviso y la ejecución se para; si queda
    # alguno, escribe cuántos son y muestra la tabla sin el índice.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
