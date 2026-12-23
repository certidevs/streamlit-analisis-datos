import time
from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas_semana.csv")

st.title("Contenedores")

with st.container(border=True):
    st.subheader("Dentro de un recuadro")
    col1, col2 = st.columns(2)
    col1.metric("Ventas", f"{ventas['importe'].sum():,.0f} €".replace(",", "."))
    col2.metric("Líneas", len(ventas))

st.space("medium")

marcador = st.empty()
for mensaje in ["Cargando", "Filtrando", "Sumando"]:
    marcador.info(mensaje)
    time.sleep(0.4)

marcador.success("Listo: los datos están en pantalla.")

st.divider()
st.write("Fuera del recuadro, el contenido ocupa todo el ancho.")
