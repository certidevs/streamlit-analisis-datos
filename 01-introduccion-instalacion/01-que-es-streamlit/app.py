from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas_semana.csv")

st.title("Ventas de la semana")
st.write(
    "Este panel resume las ventas de la semana con los datos de la tienda "
    "Brújula."
)

st.dataframe(ventas, hide_index=True)
st.bar_chart(ventas.groupby("canal")["importe"].sum())
