"""Práctica: el error que se entiende.

Rellena el código donde pone `raise NotImplementedError`, guarda y ejecuta:

    uv run streamlit run app.py

La app intenta leer un fichero que no existe. Ahora mismo muestra una traza
de Python que no dice nada. Cuando lo resuelvas, debe mostrar un mensaje con
el nombre del fichero y qué hacer, y detenerse antes de dibujar nada más.

Comprueba con los datos de Brújula:

- La página muestra un mensaje en rojo que dice que falta no_existe.csv.
- En la página no hay ninguna tabla ni indicador.

En el curso la explicación paso a paso está en la lección de pruebas.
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

# TODO: lee el fichero DATOS / "no_existe.csv" dentro de un
# try/except FileNotFoundError. En el except, escribe el mensaje con
# st.error (el nombre del fichero y qué hacer: descargar los datos con
# datos/descargar.py) y detén la app con st.stop(), para que nada de lo de
# abajo se dibuje.
raise NotImplementedError("TODO: escribe el try/except del fichero")

st.title("Clientes por ciudad")
st.dataframe(datos)