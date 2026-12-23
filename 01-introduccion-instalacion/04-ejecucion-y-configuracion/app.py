import streamlit as st

st.title("Ejecutar y configurar")

st.subheader("Secretos")

try:
    api_key = st.secrets["api_key"]
except Exception:
    api_key = ""

if api_key:
    st.success("Hay una api_key en .streamlit/secrets.toml")
else:
    st.info(
        "Sin secretos: copia .streamlit/secrets.example.toml a "
        ".streamlit/secrets.toml"
    )

st.subheader("Opciones")
st.code("streamlit run app.py --server.port 8502 --server.headless true")
st.caption(
    "config.toml se lee al arrancar; st.set_option se aplica en cada ejecución."
)
