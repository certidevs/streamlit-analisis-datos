"""Solución de la práctica 2: los filtros que se envían.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 07-estado-cache/practicas/soluciones/practica_2/app.py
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
    st.title("Filtros aplicados")

    ventas = pd.read_csv(DATOS / "ventas.csv")

    with st.form("filtros"):
        canal = st.selectbox("Canal", ["Web", "App", "Tienda"])
        importe_minimo = st.slider("Importe mínimo", 0, 300, 0)
        enviado = st.form_submit_button("Aplicar", type="primary")

    if not enviado:
        st.info("Elige los filtros y pulsa Aplicar.")
        st.stop()

    datos = ventas[(ventas["canal"] == canal) & (ventas["importe"] >= importe_minimo)]

    st.metric("Líneas", f"{len(datos):,}".replace(",", "."))
    st.metric("Ventas", euros(datos["importe"].sum()))


principal()
