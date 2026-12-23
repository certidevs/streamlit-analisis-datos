"""Solución de la práctica 2: el panel de dos años.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 01-introduccion-instalacion/practicas/soluciones/practica_2/app.py
"""

from pathlib import Path

import pandas as pd
import streamlit as st


def carpeta_datos() -> Path:
    """Sube desde esta carpeta hasta encontrar la carpeta datos del repo."""
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No encuentro la carpeta datos: ejecuta datos/descargar.py")


DATOS = carpeta_datos()


def euros(valor: float) -> str:
    """Devuelve el importe con separador de miles español, sin céntimos."""
    return f"{valor:,.0f} €".replace(",", ".")


def principal() -> None:
    st.title("Ventas de los dos años")

    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

    importe = ventas["importe"].sum()
    pedidos = ventas["pedido_id"].nunique()
    gasto = importe / pedidos

    st.metric("Ventas", euros(importe))
    st.metric("Pedidos", f"{pedidos:,}".replace(",", "."))
    st.metric("Gasto medio", euros(gasto))

    por_mes = ventas.groupby(ventas["fecha"].dt.to_period("M").dt.to_timestamp())[
        "importe"
    ].sum()
    por_mes.index = por_mes.index.strftime("%m/%Y")
    por_mes.index.name = "mes"

    st.line_chart(por_mes)

    por_categoria = (
        ventas.groupby("categoria")["importe"].sum().sort_values(ascending=False)
    )
    st.dataframe(por_categoria, height="content")


principal()
