from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")
por_categoria = ventas.groupby("categoria")["importe"].sum().sort_values(ascending=False)

st.title("Una rejilla que se adapta")
st.caption(
    "Con columns se decide cuántas columnas hay; con grid se reparten solas "
    "según el ancho de la ventana."
)

rejilla = st.grid(columns="auto", min_column_width=220, gap="medium")

for categoria, importe in por_categoria.items():
    with rejilla:
        st.metric(categoria, f"{importe:,.0f} €".replace(",", "."))

st.divider()

columnas = st.columns(3)
for columna, (categoria, importe) in zip(columnas, por_categoria.items()):
    with columna:
        st.metric(categoria, f"{importe:,.0f} €".replace(",", "."))

st.caption("La misma información, con columnas fijas de tres.")
