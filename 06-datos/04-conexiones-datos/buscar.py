from pathlib import Path

import duckdb
import streamlit as st

AQUI = Path(__file__).resolve().parent


@st.cache_resource
def conectar():
    return duckdb.connect(str(AQUI / "brujula.duckdb"), read_only=True)


con = conectar().cursor()
texto = st.text_input("Buscar producto", "Hornillo")
encontrados = con.execute(
    """
    SELECT producto, SUM(importe) AS importe
    FROM ventas
    WHERE producto ILIKE ?
    GROUP BY producto
    ORDER BY importe DESC
    """,
    [f"%{texto}%"],
).df()

st.metric("Productos encontrados", len(encontrados))
st.dataframe(encontrados)
