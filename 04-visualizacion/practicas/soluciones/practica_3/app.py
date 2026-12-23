"""Solución de la práctica 3: el gráfico que cambia de columna.

Ejecuta la misma app que practica_3/app.py, con los TODO resueltos:

    uv run streamlit run 04-visualizacion/practicas/soluciones/practica_3/app.py
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


def carpeta_datos() -> Path:
    """Sube desde esta carpeta hasta encontrar la carpeta datos del repo."""
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No encuentro la carpeta datos: ejecuta datos/descargar.py")


DATOS = carpeta_datos()


def principal() -> None:
    st.title("Ventas por categoría")

    ventas = pd.read_csv(DATOS / "ventas.csv")
    por_categoria = ventas.groupby("categoria").agg(
        importe=("importe", "sum"), unidades=("unidades", "sum")
    )

    columna = st.segmented_control(
        "Qué se mide", ["importe", "unidades"], default="importe"
    )

    fig = px.bar(
        por_categoria.reset_index(),
        x="categoria",
        y=columna,
        color=columna,
        title="Ventas por categoría",
        labels={columna: "Medido", "categoria": ""},
    )
    fig.update_layout(height=420, showlegend=False)

    st.plotly_chart(fig, width="stretch")

    total = por_categoria[columna].sum()
    if columna == "importe":
        st.caption(f"Total: {total:,.0f} €".replace(",", "."))
    else:
        st.caption(f"Total: {int(total):,} unidades".replace(",", "."))


principal()
