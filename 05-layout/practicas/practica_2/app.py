"""Práctica: las pestañas del detalle.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 05-layout/practicas/practica_2/app.py

La app organiza la semana de ventas en dos pestañas y guarda el detalle en un
bloque que se abre con un clic.

Comprueba con los datos de Brújula:

- Al abrir hay dos pestañas y un expander cerrado.
- El recuadro de arriba dice 8.717 € y 141 líneas.
- El expander lleva la tabla con las 141 filas de la semana.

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


def euros(valor: float) -> str:
    """Devuelve el importe con separador de miles español, sin céntimos."""
    return f"{valor:,.0f} €".replace(",", ".")


def principal() -> None:
    # TODO: lee ventas_semana.csv y guárdalo en ventas.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un recuadro con borde que diga las ventas de la semana y el número
    # de líneas, en dos columnas.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: dos pestañas, una por ciudad y otra por canal.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: en la pestaña de las ciudades, un gráfico de barras con el importe
    # por ciudad; en la de los canales, otro igual por canal.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un expander titulado Ver el detalle con la tabla de ventas, sin el
    # índice.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
