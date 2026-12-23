from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


@st.cache_data
def ventas() -> pd.DataFrame:
    return pd.read_csv(DATOS / "ventas.csv")


@st.cache_data(ttl=60)
def ventas_con_caducidad() -> pd.DataFrame:
    """Se recalcula sola cada 60 segundos."""
    return pd.read_csv(DATOS / "ventas.csv")


st.title("Vaciar la caché a mano")

st.metric("Líneas", f"{len(ventas()):,}".replace(",", "."))

if st.button("Vaciar la caché"):
    st.cache_data.clear()
    st.success("Caché vacía: la próxima lectura vuelve a leer el fichero.")

st.caption("Con ttl=60 la caché se refresca sola cada minuto; con clear(), cuando quieras.")
