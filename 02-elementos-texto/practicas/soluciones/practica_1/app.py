"""Solución de la práctica 1: el informe de la semana.

Ejecuta la misma app que practica_1/app.py, con los TODO resueltos:

    uv run streamlit run 02-elementos-texto/practicas/soluciones/practica_1/app.py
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
    st.title("Informe de la semana")

    ventas = pd.read_csv(DATOS / "ventas_semana.csv")

    st.caption(f"Fuente: datos de Brújula. {len(ventas)} líneas.")

    if len(ventas) == 0:
        st.error("El fichero de ventas está vacío.")
        st.stop()

    st.success(f"Datos cargados: {len(ventas)} líneas.")

    st.write(f"El importe total es {euros(ventas['importe'].sum())}.")

    with st.expander("Ver el detalle"):
        st.dataframe(ventas[["ciudad", "importe"]], hide_index=True)


principal()
