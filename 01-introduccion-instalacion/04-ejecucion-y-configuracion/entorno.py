import os

import streamlit as st

api_key = os.environ.get("STREAMLIT_DEMO_API_KEY", "")

if not api_key:
    st.error("La variable de entorno STREAMLIT_DEMO_API_KEY no está configurada.")
    st.stop()

st.write("La variable de entorno está configurada.")
