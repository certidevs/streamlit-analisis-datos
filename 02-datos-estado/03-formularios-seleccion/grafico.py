from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
por_categoria = ventas.groupby("categoria", as_index=False)["importe"].sum()

especificacion = {
    "mark": "bar",
    "encoding": {
        "x": {"field": "categoria", "type": "nominal"},
        "y": {"field": "importe", "type": "quantitative"},
    },
    "params": [{"name": "categoria", "select": {"type": "point", "encodings": ["x"]}}],
}

evento = st.vega_lite_chart(
    por_categoria, especificacion, on_select="rerun", key="categorias"
)
elegidas = [fila["categoria"] for fila in evento.selection.categoria]

if elegidas:
    detalle = ventas[ventas["categoria"].isin(elegidas)]
    st.dataframe(detalle[["fecha", "ciudad", "producto", "importe"]])
else:
    st.info("Pulsa una barra para ver sus ventas")