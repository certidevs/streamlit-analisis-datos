"""Práctica: el resumen por canal.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 09-despliegue/practicas/practica_2/app.py

La app escribe el resumen de un canal y lo deja descargar, como las piezas de
la carpeta plantillas.

Comprueba con los datos de Brújula:

- Al abrir, el canal es Web: 489.198 €, 3.380 pedidos y 145 € de ticket medio.
- Cambia a Tienda: 123.631 €, 898 pedidos y 138 €.
- Hay un botón de descarga con el resumen en CSV.

La explicación paso a paso está en las lecciones del módulo. La solución está
en soluciones/practica_2/app.py.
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
    """TODO: un DataFrame con importe, pedidos y ticket medio por canal."""
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


def principal() -> None:
    st.title("Resumen por canal")

    # TODO: lee ventas.csv y calcula el resumen con resumen().
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un desplegable de canal, con Web al abrir.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: tres indicadores con el importe, los pedidos y el ticket medio del
    # canal elegido.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un botón de descarga con el resumen en CSV.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
