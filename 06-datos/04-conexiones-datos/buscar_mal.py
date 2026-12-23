from pathlib import Path

import duckdb
import streamlit as st

AQUI = Path(__file__).resolve().parent


@st.cache_resource
def conectar():
    return duckdb.connect(str(AQUI / "brujula.duckdb"), read_only=True)


con = conectar().cursor()
texto = st.text_input("Buscar producto", "Hornillo")
# La versión que pega el texto dentro de la consulta: con un apóstrofo, DuckDB
# no puede leerla y la página muestra el error en lugar de la tabla.
encontrados = con.execute(
    f"""
    SELECT producto, SUM(importe) AS importe
    FROM ventas
    WHERE producto ILIKE '%{texto}%'
    GROUP BY producto
    ORDER BY importe DESC
    """
).df()

st.metric("Productos encontrados", len(encontrados))
st.dataframe(encontrados)
