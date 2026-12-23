import streamlit as st

st.title("Código y fórmulas")

st.header("Un bloque de código")
st.code(
    """
ventas = pd.read_csv("datos/ventas_semana.csv")
por_canal = ventas.groupby("canal")["importe"].sum()
""",
    language="python",
)

st.header("El mismo bloque, numerado")
st.code(
    """
def importe_de(ventas, ciudad):
    fila = ventas[ventas["ciudad"] == ciudad]
    return fila["importe"].sum()
""",
    language="python",
    line_numbers=True,
)

st.header("Otro lenguaje")
st.code(
    """
SELECT ciudad, SUM(importe) AS total
FROM ventas
GROUP BY ciudad
ORDER BY total DESC;
""",
    language="sql",
)

st.header("El código se muestra y se ejecuta")
with st.echo():
    total = 141 + 59
    st.write(f"Total: {total}")

with st.echo(code_location="below"):
    media = total / 2
    st.write(f"Media: {media}")
