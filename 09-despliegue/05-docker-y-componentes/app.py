from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

st.set_page_config(page_title="Panel de Brújula", layout="wide")
st.title("Panel de Brújula")

st.caption("Esta app es la que se copia dentro de la imagen de Docker.")


@st.cache_data
def ventas() -> pd.DataFrame:
    return pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


datos = ventas()
canal = st.selectbox("Canal", ["Todos", "Web", "App", "Tienda"])
if canal != "Todos":
    datos = datos[datos["canal"] == canal]

st.metric("Ventas", f"{datos['importe'].sum():,.0f} €".replace(",", "."))
st.bar_chart(datos.groupby("categoria")["importe"].sum())

st.write("Dentro de la imagen no hay carpeta datos: se montan como volumen.")
