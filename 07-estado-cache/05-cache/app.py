import time
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio


@st.cache_data
def cargar_ventas(anio):
    time.sleep(3)
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    leido = datetime.now().strftime("%H:%M:%S")
    return ventas[ventas["fecha"].dt.year == anio], leido


anio = st.selectbox("Año", [2024, 2025])
ventas, leido = cargar_ventas(anio)

st.title("Ventas de Brújula")
st.metric("Líneas de venta", f"{len(ventas):,}".replace(",", "."))
st.caption(f"Datos leídos a las {leido}")
