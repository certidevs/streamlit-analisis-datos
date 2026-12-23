import streamlit as st

st.title("Cómo se calcula el importe")

st.markdown(
    "El importe de una línea de venta es unidades por precio, menos el "
    "descuento:"
)

st.latex(r"I = u \times p \times (1 - d)")

st.markdown(
    "Con $u$ unidades, $p$ precio y $d$ descuento entre 0 y 1. El resumen de "
    "la semana suma todas las líneas:"
)

st.latex(r"T = \sum_{i=1}^{n} u_i \, p_i \, (1 - d_i)")

st.header("El código que lo hace")
st.code(
    """
ventas["importe"] = ventas["unidades"] * ventas["precio"] * (1 - ventas["descuento"])
total = ventas["importe"].sum()
""",
    language="python",
    line_numbers=True,
)

st.info("La fórmula se escribe entre $ para ir en la línea o entre $$ para centrarla.")
