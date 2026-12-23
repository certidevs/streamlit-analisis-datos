"""Solución de la práctica 2: el editor con una columna protegida.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 06-datos/practicas/soluciones/practica_2/app.py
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

    productos = pd.read_csv(DATOS / "productos.csv")

    editado = st.data_editor(
        productos,
        hide_index=True,
        num_rows="fixed",
        column_config={
            "producto_id": st.column_config.NumberColumn("Código", disabled=True, format="%d"),
            "precio": st.column_config.NumberColumn("Precio", format="%.2f €"),
            "coste": st.column_config.NumberColumn("Coste", disabled=True, format="%.2f €"),
        },
    )

    if editado.equals(productos):
        st.caption("Sin cambios: la tabla está como se leyó del fichero.")
    else:
        modificadas = int((editado != productos).any(axis=1).sum())
        st.warning(f"Has modificado {modificadas} filas.")


principal()
