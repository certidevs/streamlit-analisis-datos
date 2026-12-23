"""Solución de la práctica 3: buscar en el CSV con SQL.

Ejecuta la misma app que practica_3/app.py, con los TODO resueltos:

    uv run streamlit run 06-datos/practicas/soluciones/practica_3/app.py
"""

from pathlib import Path

import duckdb
import streamlit as st


def carpeta_datos() -> Path:
    """Sube desde esta carpeta hasta encontrar la carpeta datos del repo."""
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No encuentro la carpeta datos: ejecuta datos/descargar.py")


DATOS = carpeta_datos()
RUTA = str(DATOS / "ventas.csv")


def principal() -> None:
    st.title("Buscar productos con SQL")

    texto = st.text_input("Buscar", "Botas")

    encontrados = duckdb.connect().execute(
        """
        SELECT producto, SUM(importe) AS importe
        FROM read_csv(?, header=true)
        WHERE producto ILIKE ?
        GROUP BY producto
        ORDER BY importe DESC
        """,
        [RUTA, f"%{texto}%"],
    ).df()

    st.metric("Productos encontrados", len(encontrados))
    st.dataframe(encontrados, hide_index=True)


principal()
