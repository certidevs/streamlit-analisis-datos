"""Solución de la práctica 3: los filtros del panel.

Ejecuta la misma app que practica_3/app.py, con los TODO resueltos:

    uv run streamlit run 03-widgets-entrada/practicas/soluciones/practica_3/app.py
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
    st.title("Ventas por canal y categoría")

    ventas = pd.read_csv(DATOS / "ventas.csv")

    canal = st.selectbox("Canal", ["Web", "App", "Tienda", "Todos"])
    categorias = st.multiselect(
        "Categorías", sorted(ventas["categoria"].unique()), default=list(sorted(ventas["categoria"].unique()))
    )
    importe_minimo = st.slider("Importe mínimo por línea", 0, 400, 0)

    filtro = ventas["categoria"].isin(categorias) & (ventas["importe"] >= importe_minimo)
    if canal != "Todos":
        filtro &= ventas["canal"] == canal
    datos = ventas[filtro]

    if len(datos) == 0:
        st.warning("Con esos filtros no queda ninguna línea.")
        st.stop()

    st.metric("Ventas", euros(datos["importe"].sum()))
    st.metric("Pedidos", f"{datos['pedido_id'].nunique():,}".replace(",", "."))
    st.dataframe(datos.head(50), hide_index=True)


principal()
