from datetime import date
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio

st.set_page_config(page_title="Ventas de Brújula", layout="wide")

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ventas["mes"] = ventas["fecha"].dt.to_period("M").dt.to_timestamp()

canales = st.sidebar.segmented_control(
    "Canal",
    ["Web", "App", "Tienda"],
    selection_mode="multi",
    default=["Web", "App", "Tienda"],
)
categorias = st.sidebar.multiselect(
    "Categorías",
    sorted(ventas["categoria"].unique()),
    default=sorted(ventas["categoria"].unique()),
)
rango = st.sidebar.date_input(
    "Fechas",
    value=(date(2025, 1, 1), date(2025, 12, 31)),
    min_value=date(2024, 1, 1),
    max_value=date(2025, 12, 31),
)
solo_descuento = st.sidebar.toggle("Solo con descuento")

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


def euros(valor):
    return f"{valor:,.0f} €".replace(",", ".")


importe = datos["importe"].sum()
pedidos = datos["pedido_id"].nunique()
gasto = importe / pedidos if pedidos else 0

st.title("Ventas de Brújula")

with st.container(border=True):
    col1, col2, col3 = st.columns(3)
    col1.metric("Ventas", euros(importe))
    col2.metric("Pedidos", f"{pedidos:,}".replace(",", "."))
    col3.metric("Gasto medio", euros(gasto))

tab_mes, tab_categoria, tab_detalle = st.tabs(["Por mes", "Por categoría", "Detalle"])

with tab_mes:
    por_mes = datos.groupby("mes")["importe"].sum()
    por_mes.index = por_mes.index.strftime("%m/%Y")
    st.line_chart(por_mes)

with tab_categoria:
    por_categoria = datos.groupby("categoria")["importe"].sum().reset_index()
    fig = px.bar(
        por_categoria.sort_values("importe"),
        x="importe",
        y="categoria",
        orientation="h",
        labels={"importe": "Importe (€)", "categoria": ""},
    )
    st.plotly_chart(fig)

with tab_detalle:
    st.dataframe(
        datos[["fecha", "ciudad", "canal", "categoria", "producto", "importe"]].head(200),
        hide_index=True,
        column_config={
            "fecha": st.column_config.DateColumn("Fecha", format="DD/MM/YYYY"),
            "importe": st.column_config.NumberColumn("Importe", format="%.2f €"),
        },
    )

with st.expander("Cómo se calcula"):
    st.write(
        "Ventas suma el importe de las filas elegidas. "
        "Pedidos cuenta números de pedido distintos."
    )