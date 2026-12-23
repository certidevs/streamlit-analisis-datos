from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio


def leer(ruta, **opciones):
    try:
        return pd.read_csv(ruta, **opciones)
    except FileNotFoundError:
        st.error(
            f"Falta el fichero {Path(ruta).name}. "
            "Descarga los datos con datos/descargar.py y recarga la página."
        )
        st.stop()


@st.cache_data
def cargar_ventas():
    return leer(DATOS / "ventas.csv", parse_dates=["fecha"])


@st.cache_data
def cargar_pedidos():
    pedidos = leer(DATOS / "pedidos.csv", parse_dates=["fecha"])
    clientes = leer(DATOS / "clientes.csv")
    pedidos = pedidos.merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
    return pedidos[pedidos["estado"] != "Cancelado"]
