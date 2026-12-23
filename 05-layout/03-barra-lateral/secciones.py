from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")

with st.sidebar:
    st.header("Panel de control")

    st.subheader("Datos")
    fuente = st.radio("Fichero", ["ventas.csv", "productos.csv"], horizontal=True)
    mostrar_todo = st.toggle("Mostrar todas las filas")

    st.subheader("Presentación")
    decimales = st.slider("Decimales", 0, 2, 2)
    st.caption("Cambian el formato de la tabla, no los datos.")

with st.sidebar:
    st.divider()
    st.subheader("Filtros que se envían")
    with st.form("filtros"):
        importe_minimo = st.number_input("Importe mínimo", 0.0, 500.0, 0.0, step=10.0)
        enviado = st.form_submit_button("Aplicar")

if enviado:
    st.session_state.importe_minimo = importe_minimo

minimo = st.session_state.get("importe_minimo", 0.0)

if fuente == "ventas.csv":
    datos = ventas[ventas["importe"] >= minimo]
else:
    datos = pd.read_csv(DATOS / "productos.csv")

st.title("Una barra lateral por secciones")
st.caption(f"Importe mínimo aplicado: {minimo:.2f}")
st.dataframe(
    datos.head(20 if mostrar_todo else 10).round(decimales), hide_index=True
)
