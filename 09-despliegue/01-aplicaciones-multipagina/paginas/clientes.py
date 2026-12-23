import streamlit as st

from calculos import filtrar, pedidos_por_ciudad
from datos import cargar_pedidos

pedidos = filtrar(cargar_pedidos(), st.session_state["canal"], st.session_state["rango"])

st.title("Clientes")
st.dataframe(pedidos_por_ciudad(pedidos), width="stretch", hide_index=True)
