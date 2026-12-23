from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")

st.title("Lo que hay que leer y lo que sobra")

st.metric("Ventas", f"{ventas['importe'].sum():,.0f} €".replace(",", "."))

with st.popover("Cómo se ha calculado"):
    st.write("El importe de cada línea es unidades por precio menos descuento.")
    st.code('ventas["importe"].sum()')

with st.popover("Origen de los datos"):
    st.caption("Datos de Brújula, de enero de 2024 a diciembre de 2025.")
    st.dataframe(ventas.head(5), hide_index=True)

st.caption("Los popovers guardan lo que interrumpe; el indicador, no.")
