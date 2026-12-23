from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas_semana.csv")

st.title("Informe de la semana")

if "informe_hecho" not in st.session_state:
    st.session_state.informe_hecho = False

hay_datos = st.button("Cargar los datos")
if hay_datos:
    st.session_state.datos = ventas
    st.session_state.informe_hecho = False

if st.button("Generar el informe", disabled="datos" not in st.session_state):
    st.session_state.informe_hecho = True

if st.session_state.informe_hecho:
    total = st.session_state.datos["importe"].sum()
    st.success(f"Informe generado con {len(st.session_state.datos)} líneas.")
    st.bar_chart(st.session_state.datos.groupby("canal")["importe"].sum())
else:
    st.info("El informe aparece cuando lo pides y los datos están cargados.")

st.link_button("Documentación de los botones", "https://docs.streamlit.io")
