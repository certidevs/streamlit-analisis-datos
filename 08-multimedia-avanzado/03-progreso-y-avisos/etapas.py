from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


def etapas():
    """Las tres etapas del cálculo, con lo que produce cada una."""
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    yield "Leyendo ventas.csv", f"{len(ventas)} filas"

    por_mes = ventas.groupby(ventas["fecha"].dt.to_period("M").dt.to_timestamp())["importe"].sum()
    yield "Agrupando por mes", f"{len(por_mes)} meses"

    yield "Sumando el importe", f"{por_mes.sum():,.0f} €".replace(",", ".")


st.title("Una operación por etapas")

ultimo = ""
with st.status("Calculando el resumen", expanded=True) as estado:
    for nombre, resultado in etapas():
        estado.update(label=nombre, state="running")
        estado.write(f"{nombre}: {resultado}")
        ultimo = resultado
    estado.update(label="Resumen listo", state="complete", expanded=False)

st.caption(f"Último resultado: {ultimo}")
