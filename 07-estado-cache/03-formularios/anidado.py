from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas_semana.csv")
ciudades = sorted(ventas["ciudad"].unique())

st.title("Un formulario dentro de un expander")

if "avisos" not in st.session_state:
    st.session_state.avisos = []

with st.expander("Enviar un aviso de la tienda"):
    with st.form("aviso", clear_on_submit=True):
        ciudad = st.selectbox("Ciudad", ciudades)
        mensaje = st.text_area("Qué ha pasado", height=80)
        enviado = st.form_submit_button("Enviar", type="primary")

    if enviado and not mensaje.strip():
        st.error("Escribe el mensaje antes de enviarlo.")
    elif enviado:
        st.session_state.avisos.append({"ciudad": ciudad, "mensaje": mensaje.strip()})
        st.success("Aviso guardado en la sesión.")

st.metric("Avisos enviados", len(st.session_state.avisos))

with st.expander("Ver los avisos"):
    for aviso in st.session_state.avisos:
        st.write(f"{aviso['ciudad']}: {aviso['mensaje']}")
