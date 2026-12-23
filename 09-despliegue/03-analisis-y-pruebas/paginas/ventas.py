import streamlit as st

from calculos import filtrar, ventas_por_mes
from datos import cargar_ventas

ventas = filtrar(cargar_ventas(), st.session_state["canal"], st.session_state["rango"])

st.title("Ventas")
col1, col2 = st.columns(2)
col1.metric("Ventas", f"{ventas['importe'].sum():,.0f} €".replace(",", "."))
col2.metric("Pedidos", f"{ventas['pedido_id'].nunique():,}".replace(",", "."))
st.line_chart(ventas_por_mes(ventas))
st.page_link(
    "paginas/devoluciones.py",
    label="Devoluciones de la web",
    icon=":material/undo:",
    query_params={"canal": "Web"},
)
