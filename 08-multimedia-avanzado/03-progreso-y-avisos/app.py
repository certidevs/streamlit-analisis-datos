import time
from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")

st.title("Progreso, spinner y aviso")

if st.button("Cargar las ventas"):
    barra = st.progress(0, text="Leyendo el fichero")
    for paso in range(1, 4):
        time.sleep(0.3)
        barra.progress(paso / 3, text=f"Paso {paso} de 3")
    barra.empty()
    st.success("Datos cargados.")

with st.spinner("Preparando el resumen"):
    time.sleep(0.5)
    resumen = ventas.groupby("categoria")["importe"].sum().round(2)

st.dataframe(resumen, height="content")

if st.button("Avisar"):
    st.toast("El panel se ha actualizado.")

st.caption("El toast dura unos segundos; el resto se queda en la página.")
