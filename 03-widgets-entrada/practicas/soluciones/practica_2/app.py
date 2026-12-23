"""Solución de la práctica 2: el buscador de productos.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 03-widgets-entrada/practicas/soluciones/practica_2/app.py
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

    catalogo = pd.read_csv(DATOS / "productos.csv")

    busqueda = st.text_input("Buscar", placeholder="Escribe para filtrar")
    precio_minimo = st.number_input(
        "Precio mínimo", min_value=0.0, max_value=500.0, value=0.0, step=10.0
    )

    filtro = catalogo["producto"].str.contains(busqueda.strip(), case=False, na=False)
    filtro &= catalogo["precio"] >= precio_minimo
    resultados = catalogo[filtro]

    if len(resultados) == 0:
        st.warning("No hay productos con ese nombre y ese precio.")
        st.stop()

    st.write(f"{len(resultados)} productos.")
    st.dataframe(resultados, hide_index=True)


principal()
