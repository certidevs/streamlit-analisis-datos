from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

st.title("Del deslizante al filtro")

lineas = st.slider("Líneas a mirar", 10, 500, 100, step=10)
descuento = st.slider("Descuento mínimo", 0.0, 0.5, 0.0, step=0.05, format="%.2f")
tamano = st.select_slider(
    "Tamaño del pedido",
    options=["Pequeño", "Mediano", "Grande"],
    value="Mediano",
)
solo_descuento = st.toggle("Solo con descuento", value=False)
mostrar_tabla = st.checkbox("Mostrar la tabla", value=False)

filtro = ventas["descuento"] >= descuento
if solo_descuento:
    filtro &= ventas["descuento"] > 0
datos = ventas[filtro].head(lineas)

st.write(f"{len(datos)} líneas, tamaño del pedido: {tamano}")
st.bar_chart(datos.groupby("categoria")["importe"].sum())

if mostrar_tabla:
    st.dataframe(datos[["fecha", "producto", "importe"]], hide_index=True)
else:
    st.caption("Marca la casilla para ver la tabla.")
