from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ventas["mes"] = ventas["fecha"].dt.to_period("M").dt.to_timestamp()

st.title("Ventas filtradas")

canales = st.segmented_control(
    "Canal",
    ["Web", "App", "Tienda"],
    selection_mode="multi",
    default=["Web", "App", "Tienda"],
)
categorias = st.multiselect(
    "Categorías",
    sorted(ventas["categoria"].unique()),
    default=sorted(ventas["categoria"].unique()),
)
rango = st.date_input(
    "Fechas",
    value=(date(2025, 1, 1), date(2025, 12, 31)),
    min_value=date(2024, 1, 1),
    max_value=date(2025, 12, 31),
)
solo_descuento = st.toggle("Solo con descuento")

if not canales or not categorias or len(rango) != 2:
    st.info("Elige al menos un canal y una categoría, y un rango de fechas completo.")
    st.stop()

desde, hasta = rango
filtro = (
    ventas["canal"].isin(canales)
    & ventas["categoria"].isin(categorias)
    & ventas["fecha"].dt.date.between(desde, hasta)
)
if solo_descuento:
    filtro &= ventas["descuento"] > 0
datos = ventas[filtro]

col1, col2 = st.columns(2)
col1.metric("Ventas", f"{datos['importe'].sum():,.0f} €".replace(",", "."))
col2.metric("Pedidos", f"{datos['pedido_id'].nunique():,}".replace(",", "."))

por_mes = datos.groupby("mes")["importe"].sum()
por_mes.index = por_mes.index.strftime("%m/%Y")
st.line_chart(por_mes)