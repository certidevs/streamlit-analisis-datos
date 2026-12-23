from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
categorias = sorted(ventas["categoria"].unique())

st.set_page_config(page_title="Ventas filtradas", layout="wide")

with st.sidebar:
    st.header("Filtros")
    canales = st.segmented_control(
        "Canal",
        ["Web", "App", "Tienda"],
        selection_mode="multi",
        default=["Web", "App", "Tienda"],
    )
    categorias_elegidas = st.multiselect("Categorías", categorias, default=categorias)
    rango = st.date_input(
        "Fechas",
        value=(date(2024, 1, 1), date(2025, 12, 31)),
        min_value=date(2024, 1, 1),
        max_value=date(2025, 12, 31),
    )
    solo_descuento = st.toggle("Solo con descuento")

if not canales or not categorias_elegidas or len(rango) != 2:
    st.info("Elige al menos un canal y una categoría, y un rango de fechas completo.")
    st.stop()

desde, hasta = rango
filtro = (
    ventas["canal"].isin(canales)
    & ventas["categoria"].isin(categorias_elegidas)
    & ventas["fecha"].dt.date.between(desde, hasta)
)
if solo_descuento:
    filtro &= ventas["descuento"] > 0
datos = ventas[filtro]


def euros(valor: float) -> str:
    return f"{valor:,.0f} €".replace(",", ".")


st.title("Ventas filtradas")
col1, col2, col3 = st.columns(3)
col1.metric("Ventas", euros(datos["importe"].sum()))
col2.metric("Pedidos", f"{datos['pedido_id'].nunique():,}".replace(",", "."))
col3.metric("Líneas", f"{len(datos):,}".replace(",", "."))

por_mes = datos.groupby(datos["fecha"].dt.to_period("M").dt.to_timestamp())["importe"].sum()
por_mes.index = por_mes.index.strftime("%m/%Y")
st.line_chart(por_mes)

with st.expander("Ver las primeras líneas"):
    st.dataframe(datos.head(200), hide_index=True)
