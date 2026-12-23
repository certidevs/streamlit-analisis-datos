"""Solución de la práctica 1: el catálogo con su formato.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 06-datos/practicas/soluciones/practica_1/app.py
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

    catalogo = pd.read_csv(DATOS / "productos.csv")

    categoria = st.selectbox("Categoría", ["Todas"] + sorted(catalogo["categoria"].unique()))
    busqueda = st.text_input("Buscar", placeholder="Escribe para filtrar")

    filtro = catalogo["categoria"].eq(categoria) if categoria != "Todas" else True
    filtro = filtro & catalogo["producto"].str.contains(busqueda.strip(), case=False, na=False)
    resultados = catalogo[filtro]

    st.dataframe(
        resultados,
        hide_index=True,
        column_config={
            "producto": st.column_config.TextColumn("Producto", width="medium"),
            "precio": st.column_config.NumberColumn("Precio", format="%.2f €"),
            "coste": st.column_config.NumberColumn("Coste", format="%.2f €"),
        },
    )

    st.caption(f"{len(resultados)} filas.")


principal()
