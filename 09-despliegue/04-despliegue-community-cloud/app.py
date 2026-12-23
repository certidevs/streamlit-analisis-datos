from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


@st.cache_data
def ventas() -> pd.DataFrame:
    return pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def aviso_de_secreto() -> None:
    """Un secreto ausente no debe tumbar la app publicada."""
    try:
        aviso = st.secrets["aviso"]
    except Exception:
        aviso = "Sin aviso configurado en los secretos."
    st.caption(aviso)


st.set_page_config(page_title="Panel de Brújula", layout="wide")
st.title("Panel de Brújula")

aviso_de_secreto()

datos = ventas()
anio = st.selectbox("Año", ["Los dos años", "2024", "2025"])
if anio != "Los dos años":
    datos = datos[datos["fecha"].dt.year == int(anio)]

col1, col2, col3 = st.columns(3)
col1.metric("Ventas", f"{datos['importe'].sum():,.0f} €".replace(",", "."))
col2.metric("Pedidos", f"{datos['pedido_id'].nunique():,}".replace(",", "."))
col3.metric("Líneas", f"{len(datos):,}".replace(",", "."))

st.bar_chart(datos.groupby("categoria")["importe"].sum())
