from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
canales = sorted(ventas["canal"].unique())

st.title("Filtros que se envían a la vez")

with st.form("filtros"):
    canal = st.selectbox("Canal", canales, index=canales.index("Web"))
    desde = st.date_input("Desde", value=pd.Timestamp("2024-01-01").date())
    importe_minimo = st.number_input("Importe mínimo", 0.0, 500.0, 0.0, step=10.0)
    enviado = st.form_submit_button("Aplicar", type="primary")

if not enviado:
    st.info("Elige los filtros y pulsa Aplicar: nada se calcula antes.")
    st.stop()

errores = []
if desde > pd.Timestamp("2025-12-31").date():
    errores.append("La fecha del inicio no puede ser posterior a diciembre de 2025.")
if importe_minimo > 400:
    errores.append("Con ese importe mínimo no queda casi nada: baja el límite.")

if errores:
    for error in errores:
        st.error(error)
    st.stop()

datos = ventas[(ventas["canal"] == canal) & (ventas["fecha"].dt.date >= desde)]
datos = datos[datos["importe"] >= importe_minimo]

st.success(f"Filtros aplicados a {canal}.")
st.metric("Líneas", f"{len(datos):,}".replace(",", "."))
st.metric("Ventas", f"{datos['importe'].sum():,.0f} €".replace(",", "."))
