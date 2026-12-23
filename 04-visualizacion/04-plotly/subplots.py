from pathlib import Path

import pandas as pd
import plotly.express as px
from plotly.subplots import make_subplots
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
ventas["mes"] = ventas["fecha"].dt.to_period("M").dt.to_timestamp()

por_mes = ventas.groupby("mes").agg(
    importe=("importe", "sum"), pedidos=("pedido_id", "nunique")
)
por_canal = ventas.pivot_table(index="mes", columns="canal", values="importe", aggfunc="sum")

fig = make_subplots(
    rows=2,
    cols=1,
    shared_xaxes=True,
    subplot_titles=("Importe por mes", "Importe por canal"),
    vertical_spacing=0.12,
)

fig.add_trace(px.line(por_mes, x=por_mes.index, y="importe").data[0], row=1, col=1)
for canal in por_canal.columns:
    fig.add_trace(
        px.line(por_canal, x=por_canal.index, y=canal).data[0], row=2, col=1
    )

fig.update_layout(height=620, showlegend=False, title_text="Ventas de Brújula")
st.plotly_chart(fig, use_container_width=True)

st.caption("shared_xaxes=True deja los dos gráficos con la misma escala de fechas.")
