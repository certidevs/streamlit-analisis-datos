"""Práctica: la lista que recuerda.

Rellena el código donde pone `raise NotImplementedError`, guarda y ejecuta:

    uv run streamlit run app.py

La app marca productos favoritos de una ciudad. La lista vive en
`st.session_state`, así que sobrevive a los cambios de ciudad.

Comprueba con los datos de Brújula:

- Al abrir, el indicador de favoritos marca 0.
- Marca un producto y cambia de ciudad: el indicador sigue en 1.
- Pulsa Vaciar: el indicador vuelve a 0.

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

st.title("Productos favoritos")

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ciudades = sorted(ventas["ciudad"].unique())
ciudad = st.selectbox("Ciudad", ciudades)
productos = sorted(ventas[ventas["ciudad"] == ciudad]["producto"].unique())
producto = st.selectbox("Producto", productos)

# TODO 1: crea la clave "favoritos" en st.session_state con una lista vacía,
# solo la primera vez que no exista. Sin ese if, la primera ejecución
# intentaría leer una clave que todavía no existe.
raise NotImplementedError("TODO 1: crea st.session_state.favoritos")


def marcar(producto):
    # TODO 2: añade "producto" a la lista de favoritos. Esta función se
    # ejecuta antes de volver a dibujar la página, porque el botón la usa
    # con on_click.
    raise NotImplementedError("TODO 2: añade el producto a la lista")


st.button("Añadir a favoritos", on_click=marcar, args=(producto,))

# TODO 3: un botón Vaciar que deje la lista en blanco. Necesita su propio
# if: sin él, la lista se vaciaría en cada ejecución. Ponlo antes del
# indicador, para que el clic se vea en la misma ejecución.
raise NotImplementedError("TODO 3: el botón Vaciar")

st.metric("Favoritos", len(st.session_state["favoritos"]))

st.write("Favoritos:", st.session_state["favoritos"])