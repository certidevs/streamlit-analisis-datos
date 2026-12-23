"""Práctica: el progreso y el aviso.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 08-multimedia-avanzado/practicas/practica_1/app.py

La app recorre las categorías de una en una, enseña el avance y avisa al
terminar.

Comprueba con los datos de Brújula:

- Al abrir no hay barra ni mensaje: solo el botón.
- Pulsa Preparar el resumen: aparece el mensaje verde con las 6 categorías.
- Pulsa Avisar y sale un aviso que se cierra solo.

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
    st.title("Preparar el resumen")

    # TODO: un botón Preparar el resumen.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: si se ha pulsado, una barra de progreso que recorra las categorías
    # del fichero y escriba en qué va.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: al terminar, quita la barra y escribe un mensaje verde con el
    # número de categorías.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un botón Avisar que muestre un aviso que se cierra solo.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
