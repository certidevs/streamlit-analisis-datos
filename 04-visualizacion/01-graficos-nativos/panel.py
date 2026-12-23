from datetime import date
from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


def euros(valor: float) -> str:
    return f"{valor:,.0f} €".replace(",", ".")


@st.cache_data
def ventas_por_mes() -> pd.DataFrame:
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas["mes"] = ventas["fecha"].dt.to_period("M").dt.to_timestamp()
    return ventas


ventas = ventas_por_mes()

st.set_page_config(page_title="Panel de ventas", layout="wide")
st.title("Panel de ventas")

periodo = st.selectbox("Período", ["Los dos años", "2024", "2025"])
anio = None if periodo == "Los dos años" else int(periodo)
datos = ventas if anio is None else ventas[ventas["fecha"].dt.year == anio]

col1, col2, col3 = st.columns(3)
col1.metric("Ventas", euros(datos["importe"].sum()))
col2.metric("Pedidos", f"{datos['pedido_id'].nunique():,}".replace(",", "."))
col3.metric(
    "Mejor mes",
    datos.groupby(datos["fecha"].dt.month)["importe"].sum().idxmax(),
)

col_izq, col_der = st.columns(2)
with col_izq:
    st.subheader("Ventas y líneas por mes")
    por_mes = datos.groupby("mes").agg(
        importe=("importe", "sum"), lineas=("importe", "size")
    )
    st.line_chart(por_mes)

with col_der:
    st.subheader("Ventas por categoría")
    por_categoria = datos.groupby("categoria")["importe"].sum().sort_values()
    st.bar_chart(por_categoria, horizontal=True)

st.caption("El filtro cambia los datos y los gráficos se dibujan solos.")
