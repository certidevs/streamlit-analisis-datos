"""Práctica: el panel de dos años.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 01-introduccion-instalacion/practicas/practica_2/app.py

La app resume las ventas de los dos años completos con tres indicadores, un
gráfico de líneas por mes y una tabla por categoría.

Comprueba con los datos de Brújula:

- Ventas 866.688 €, pedidos 6.043 y gasto medio 143 €.
- La tabla empieza por Ropa, con 241.197 €.
- El gráfico tiene una línea por cada mes, de enero de 2024 a diciembre de 2025.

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


def principal() -> None:
    st.title("Ventas de los dos años")

    # TODO: lee ventas.csv y convierte la columna fecha en fechas de verdad.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: suma el importe, cuenta los pedidos distintos y divide una por otro.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    st.metric("Ventas", euros(importe))
    st.metric("Pedidos", f"{pedidos:,}".replace(",", "."))
    st.metric("Gasto medio", euros(gasto))

    # TODO: agrupa el importe por mes y déjalo como índice con etiqueta "mes".
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    st.line_chart(por_mes)

    # TODO: suma el importe por categoría, de mayor a menor, y muestra la tabla.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
