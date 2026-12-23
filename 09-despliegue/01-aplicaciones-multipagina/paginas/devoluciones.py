import streamlit as st

from calculos import devoluciones_por_canal, filtrar
from datos import cargar_pedidos

pedidos = filtrar(cargar_pedidos(), st.session_state["canal"], st.session_state["rango"])

st.title("Devoluciones")
st.dataframe(devoluciones_por_canal(pedidos), width="stretch", hide_index=True)
