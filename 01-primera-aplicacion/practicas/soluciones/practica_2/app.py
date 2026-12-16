"""Solución de la práctica 2: los indicadores de 2025 por canal.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 01-primera-aplicacion/practicas/soluciones/practica_2/app.py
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


def euros(valor):
    """Escribe un importe como 468.401 €: miles con punto y sin decimales."""
    return f"{valor:,.0f} €".replace(",", ".")


def cambio(actual, anterior):
    """La diferencia en porcentaje entre dos cifras, con signo delante."""
    return f"{(actual / anterior - 1) * 100:+.0f} %"


def ventas_por_canal(ventas: pd.DataFrame, anio: int) -> pd.DataFrame:
    las_filas = ventas[ventas["anio"] == anio]
    return (
        las_filas.groupby("canal")
        .agg(importe=("importe", "sum"), pedidos=("pedido_id", "nunique"))
        .reset_index()
    )


def principal():
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas["anio"] = ventas["fecha"].dt.year

    por_2025 = ventas_por_canal(ventas, 2025)
    por_2024 = ventas_por_canal(ventas, 2024)

    st.title("Ventas de 2025 por canal, frente a 2024")

    comparacion = por_2025.merge(por_2024, on="canal", suffixes=("", "_2024"))
    for fila in comparacion.itertuples():
        st.metric(
            f"Ventas {fila.canal}",
            euros(fila.importe),
            cambio(fila.importe, fila.importe_2024),
        )

    total = por_2025["importe"].sum()
    tabla = por_2025.assign(cuota=por_2025["importe"] / total * 100)
    st.dataframe(
        tabla,
        hide_index=True,
        column_config={
            "pedidos": st.column_config.NumberColumn("Pedidos"),
            "importe": st.column_config.NumberColumn("Importe", format="%.0f €"),
            "cuota": st.column_config.ProgressColumn(
                "Parte del año", format="%.1f %%", min_value=0, max_value=100
            ),
        },
    )


principal()