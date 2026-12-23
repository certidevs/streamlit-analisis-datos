"""Solución de la práctica 1: la evolución y el reparto.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 04-visualizacion/practicas/soluciones/practica_1/app.py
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
    st.title("Evolución y reparto")

    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas["mes"] = ventas["fecha"].dt.to_period("M").dt.to_timestamp()

    por_mes = ventas.groupby("mes")["importe"].sum()
    mejor = por_mes.idxmax()

    st.metric("Mejor mes", euros(por_mes.max()))

    st.line_chart(por_mes)
    st.bar_chart(
        ventas.groupby("categoria")["importe"].sum(), stack=False
    )

    st.caption(f"El mes con más venta es {mejor:%m/%Y}.")


principal()
