import streamlit as st

st.title("Ficha técnica del importe")

st.header("Descripción matemática")
st.markdown("El importe de cada línea sale de unidades, precio y descuento:")
st.latex(r"I = u \times p \times (1 - d)")
st.markdown("Y el total de un grupo es la suma de sus líneas:")
st.latex(r"T_g = \sum_{i \in g} I_i")

st.header("Implementación en Python")
st.code(
    """
resumen = (
    ventas.groupby("canal")
    .agg(importe=("importe", "sum"), lineas=("importe", "size"))
    .sort_values("importe", ascending=False)
)
""",
    language="python",
    line_numbers=True,
)

st.header("Resultado")
col1, col2 = st.columns(2)
col1.metric("Importe de la semana", "8.717 €")
col2.metric("Líneas", "141")

st.caption("La ficha se puede leer sin ejecutar nada: esa es su gracia.")
