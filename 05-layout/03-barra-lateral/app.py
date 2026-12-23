from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

with st.sidebar:
    st.header("Filtros")
    canal = st.selectbox("Canal", ["Todos", "Web", "App", "Tienda"])
    ciudades = st.multiselect(
        "Ciudades", sorted(ventas["ciudad"].unique()), default=["Madrid"]
    )
    desde = st.date_input("Desde", value=date(2024, 1, 1))
    st.caption("Los filtros se aplican al pulsar un control, no al soltarlo.")

if not ciudades:
    st.title("Ventas con la barra lateral")
    st.info("Elige al menos una ciudad: sin selección no se dibuja nada.")
    st.stop()

datos = ventas[ventas["fecha"].dt.date >= desde]
if canal != "Todos":
    datos = datos[datos["canal"] == canal]
datos = datos[datos["ciudad"].isin(ciudades)]

st.title("Ventas con la barra lateral")

if len(datos) == 0:
    st.warning("Con esos filtros no queda ninguna línea.")
    st.stop()

col1, col2 = st.columns(2)
col1.metric("Ventas", f"{datos['importe'].sum():,.0f} €".replace(",", "."))
col2.metric("Líneas", f"{len(datos):,}".replace(",", "."))

st.bar_chart(datos.groupby("categoria")["importe"].sum())

with st.sidebar:
    st.divider()
    st.caption(f"{datos['pedido_id'].nunique():,} pedidos en la selección".replace(",", "."))
