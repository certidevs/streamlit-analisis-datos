from datetime import date

import streamlit as st

valores = st.query_params

canal = st.selectbox(
    "Canal",
    ["Web", "App", "Tienda"],
    index=["Web", "App", "Tienda"].index(valores.get("canal", "Web")),
    key="canal",
)
desde = st.date_input(
    "Desde", value=date.fromisoformat(valores.get("desde", "2024-01-01")), key="desde"
)

st.query_params["canal"] = canal
st.query_params["desde"] = desde.isoformat()

st.title("Los filtros en la dirección")
st.caption("Copia la dirección del navegador: los filtros van dentro.")
st.json(dict(st.query_params))

st.info("Una dirección con filtros se puede pegar en un mensaje y funciona.")
