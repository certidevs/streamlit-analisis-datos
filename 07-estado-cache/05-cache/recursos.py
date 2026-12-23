from pathlib import Path

import duckdb
import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


@st.cache_resource
def conectar() -> duckdb.DuckDBPyConnection:
    """Abre la conexión una sola vez: se comparte entre ejecuciones y sesiones."""
    return duckdb.connect()


@st.cache_data
def lineas() -> pd.DataFrame:
    """Devuelve una copia de los datos: modificarla no estropea la caché."""
    return pd.read_csv(DATOS / "ventas.csv")


con = conectar()
datos = lineas()

st.title("Dos cachés, dos usos")

id_con = id(con)
st.write(f"La conexión se reutiliza: {id_con}")

por_canal = datos.groupby("canal")["importe"].sum().round(2).reset_index()
st.dataframe(por_canal, hide_index=True)

consulta = con.execute("SELECT COUNT(*) AS lineas FROM datos").df()
st.metric("Líneas leídas", f"{consulta.loc[0, 'lineas']:,}".replace(",", "."))

st.caption("cache_data copia el resultado; cache_resource comparte el objeto.")
