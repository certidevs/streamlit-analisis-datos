import io
import json
from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas_semana.csv")
resumen = ventas.groupby("canal")["importe"].sum().round(2).reset_index()

st.title("Descargar los datos")

csv = resumen.to_csv(index=False).encode("utf-8")
st.download_button(
    "Descargar en CSV",
    data=csv,
    file_name="resumen_semana.csv",
    mime="text/csv",
)

informe = "Resumen de la semana\n\n" + resumen.to_string(index=False)
st.download_button(
    "Descargar el informe en texto",
    data=informe.encode("utf-8"),
    file_name="resumen_semana.txt",
    mime="text/plain",
)

buffer = io.StringIO()
json.dump(resumen.to_dict(orient="records"), buffer, ensure_ascii=False, indent=2)
st.download_button(
    "Descargar en JSON",
    data=buffer.getvalue().encode("utf-8"),
    file_name="resumen_semana.json",
    mime="application/json",
)

st.caption("El botón de descarga se desactiva con disabled=True si falta algo.")
