from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


@st.cache_data
def ventas() -> pd.DataFrame:
    return pd.read_csv(DATOS / "ventas.csv")


datos = ventas()

st.title("Altair: el gráfico se declara")

seleccion = alt.selection_point(fields=["categoria"], on="click", name="point")

por_categoria = datos.groupby("categoria")["importe"].sum().reset_index()

grafico = (
    alt.Chart(por_categoria)
    .mark_bar()
    .encode(
        x=alt.X("categoria", sort="-y", title=""),
        y=alt.Y("importe", title="Importe (€)"),
        color=alt.condition(seleccion, alt.value("#1F77B4"), alt.value("#CCCCCC")),
        tooltip=["categoria", "importe"],
    )
    .add_params(seleccion)
    .properties(height=340)
)

evento = st.altair_chart(
    grafico, width="stretch", on_select="rerun", selection_mode=["point"]
)

puntos = evento.selection.get("point", {})
elegidas = [punto["categoria"] for punto in puntos.get("points", [])]
if elegidas:
    st.write(f"Elegidas: {', '.join(elegidas)}")
else:
    st.caption("Haz clic en una barra para elegirla.")
