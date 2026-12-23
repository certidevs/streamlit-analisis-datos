"""Solución de la práctica 1: el panel privado.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 09-despliegue/practicas/soluciones/practica_1/app.py
"""

import streamlit as st

CORREOS_PERMITIDOS = ["ana@ejemplo.es", "luis@ejemplo.es"]


def principal() -> None:
    if "usuario" not in st.session_state:
        st.session_state.usuario = None

    if st.session_state.usuario is None:
        st.title("Acceso al panel")
        correo = st.text_input("Correo", placeholder="nombre@ejemplo.es")

        if st.button("Entrar", type="primary"):
            if correo.strip() in CORREOS_PERMITIDOS:
                st.session_state.usuario = correo.strip()
                st.rerun()
            else:
                st.error("Ese correo no está en la lista.")

        st.stop()

    st.title("Panel privado")
    st.write(f"Sesión de {st.session_state.usuario}")

    if st.button("Cerrar sesión"):
        st.session_state.usuario = None
        st.rerun()


principal()
