from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
por_categoria = ventas.groupby("categoria")["importe"].sum().sort_values()

st.title("Plotly Express y Graph Objects")

estilo = st.segmented_control("Estilo", ["Express", "Graph Objects"], default="Express")

if estilo == "Express":
    fig = px.bar(
        por_categoria.reset_index(),
        x="categoria",
        y="importe",
        color="importe",
        labels={"importe": "Importe (€)", "categoria": ""},
        title="Ventas por categoría",
    )
else:
    fig = go.Figure(
        go.Bar(
            x=por_categoria.index,
            y=por_categoria.values,
            marker_color="#1F77B4",
            text=[f"{valor:,.0f}" for valor in por_categoria.values],
            textposition="outside",
        )
    )
    fig.update_layout(title="Ventas por categoría", yaxis_title="Importe (€)")

fig.update_layout(height=420, showlegend=False)
st.plotly_chart(fig, use_container_width=True)

por_mes = ventas.groupby(ventas["fecha"].dt.to_period("M").dt.to_timestamp())["importe"].sum()
fig_mes = px.line(x=por_mes.index, y=por_mes.values, labels={"x": "Mes", "y": "Importe (€)"})
st.plotly_chart(fig_mes, use_container_width=True)

st.caption("Express escribe una línea; Graph Objects controla cada trazo.")
