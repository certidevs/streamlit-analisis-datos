from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ventas["mes"] = ventas["fecha"].dt.to_period("M").dt.to_timestamp()

st.title("Los cuatro gráficos de Streamlit")

por_mes = ventas.groupby("mes")["importe"].sum()
st.subheader("Línea: la evolución en el tiempo")
st.line_chart(por_mes, x_label="Mes", y_label="Importe (€)")

por_categoria = ventas.groupby("categoria")["importe"].sum().reset_index()
st.subheader("Barras: comparar categorías")
st.bar_chart(por_categoria, x="categoria", y="importe", stack=False)

st.subheader("Área: el peso de cada canal en el mes")
por_canal = ventas.pivot_table(
    index="mes", columns="canal", values="importe", aggfunc="sum"
)
st.area_chart(por_canal)

st.subheader("Dispersión: unidades frente a importe por pedido")
por_pedido = ventas.groupby("pedido_id").agg(
    unidades=("unidades", "sum"), importe=("importe", "sum")
)
st.scatter_chart(por_pedido, x="unidades", y="importe", size="importe")

st.caption("st.bar_chart apila por defecto; con stack=False pone las barras juntas.")
