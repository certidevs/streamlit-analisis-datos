from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

st.title("Control de calidad de las ventas")

ventas = pd.read_csv(DATOS / "ventas.csv")

sin_importe = ventas["importe"].isna().sum()
sin_fecha = ventas["fecha"].isna().sum()
importes_cero = (ventas["importe"] <= 0).sum()
duplicadas = ventas.duplicated().sum()

if sin_importe or sin_fecha:
    st.error("Faltan datos: revisa el fichero antes de publicar el panel.")
    st.stop()

if importes_cero or duplicadas:
    st.warning("Hay líneas que revisa una persona antes de sumar.")
else:
    st.success("Los datos pasan los tres controles.")

st.caption(
    f"{len(ventas):,} líneas leídas, {ventas['pedido_id'].nunique():,} pedidos.".replace(",", ".")
)

with st.expander("Ver el detalle de los controles"):
    st.write(f"Líneas con importe a cero o negativo: {importes_cero}")
    st.write(f"Filas duplicadas: {duplicadas}")
    st.write(f"Fechas sin valor: {sin_fecha}")

st.info("Un mensaje claro ahorra más tiempo que un comentario en el código.")
