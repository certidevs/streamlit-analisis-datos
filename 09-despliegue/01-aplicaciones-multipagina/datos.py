from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio


@st.cache_data
def cargar_ventas():
    return pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


@st.cache_data
def cargar_pedidos():
    pedidos = pd.read_csv(DATOS / "pedidos.csv", parse_dates=["fecha"])
    clientes = pd.read_csv(DATOS / "clientes.csv")
    pedidos = pedidos.merge(clientes[["cliente_id", "ciudad"]], on="cliente_id")
    return pedidos[pedidos["estado"] != "Cancelado"]
