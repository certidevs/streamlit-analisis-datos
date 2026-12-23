from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

st.title("Tres lecturas del mismo dato")
st.caption("Las tres pestañas se calculan; solo se ve la que está abierta.")

pestana_mes, pestana_categoria, pestana_detalle = st.tabs(
    ["Por mes", "Por categoría", "Detalle"]
)

with pestana_mes:
    por_mes = ventas.groupby(ventas["fecha"].dt.to_period("M").dt.to_timestamp())["importe"].sum()
    por_mes.index = por_mes.index.strftime("%m/%Y")
    st.line_chart(por_mes)

with pestana_categoria:
    por_categoria = ventas.groupby("categoria")["importe"].sum().sort_values()
    st.bar_chart(por_categoria, horizontal=True)

with pestana_detalle:
    st.dataframe(
        ventas[["fecha", "ciudad", "canal", "producto", "importe"]].head(200),
        hide_index=True,
    )

st.divider()

with st.expander("Cómo se calcula cada cifra"):
    st.write(
        "Ventas suma el importe de las filas elegidas. Pedidos cuenta números "
        "de pedido distintos, porque un pedido puede tener varias líneas."
    )
