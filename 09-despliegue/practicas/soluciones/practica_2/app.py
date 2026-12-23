"""Solución de la práctica 2: el resumen por canal.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 09-despliegue/practicas/soluciones/practica_2/app.py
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


def resumen(datos: pd.DataFrame) -> pd.DataFrame:
    """Importe, pedidos y ticket medio por canal."""
    por_canal = datos.groupby("canal").agg(
        importe=("importe", "sum"), pedidos=("pedido_id", "nunique")
    )
    por_canal["ticket"] = por_canal["importe"] / por_canal["pedidos"]
    return por_canal.reset_index().sort_values("importe", ascending=False)


def principal() -> None:
    st.title("Resumen por canal")

    ventas = pd.read_csv(DATOS / "ventas.csv")
    tabla = resumen(ventas)

    canal = st.selectbox("Canal", tabla["canal"], index=0)
    fila = tabla[tabla["canal"] == canal].iloc[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("Ventas", euros(fila["importe"]))
    col2.metric("Pedidos", f"{int(fila['pedidos']):,}".replace(",", "."))
    col3.metric("Ticket medio", euros(fila["ticket"]))

    st.download_button(
        "Descargar el resumen",
        data=tabla.to_csv(index=False).encode("utf-8"),
        file_name="resumen_por_canal.csv",
        mime="text/csv",
    )


principal()
