from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

st.title("Una tabla que se puede ordenar")

columnas = st.multiselect(
    "Columnas",
    ["fecha", "ciudad", "canal", "categoria", "producto", "unidades", "importe"],
    default=["fecha", "ciudad", "canal", "producto", "importe"],
)

st.dataframe(
    ventas[columnas].head(500),
    hide_index=True,
    height=320,
    column_config={
        "fecha": st.column_config.DateColumn("Fecha", format="DD/MM/YYYY"),
        "importe": st.column_config.NumberColumn("Importe", format="%.2f €"),
        "unidades": st.column_config.ProgressColumn(
            "Unidades", min_value=0, max_value=20
        ),
    },
)

st.caption("500 filas de las 12.638 del fichero, para que la tabla responda.")
