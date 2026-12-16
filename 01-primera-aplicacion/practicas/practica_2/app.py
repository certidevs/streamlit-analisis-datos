"""Práctica: los indicadores de 2025 por canal.

Rellena el código donde pone `raise NotImplementedError`, guarda y ejecuta:

    uv run streamlit run app.py

La app compara 2025 con 2024 canal a canal, con un indicador por canal y su
diferencia, y una tabla con los pedidos, el importe y la cuota de cada canal.

Comprueba con los datos de Brújula:

- Web: 267.492 € y un +21 % frente a 2024.
- Tienda: 65.864 € y un +14 %.
- La tabla escribe el importe sin decimales y con el símbolo del euro.

En el curso la explicación paso a paso está en las lecciones del módulo.
La solución está en soluciones/practica_2/app.py.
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
    """TODO: una fila por canal con el importe vendido y los pedidos del año.

    Agrupa por canal y suma el importe; los pedidos salen de contar los
    números de pedido distintos (`nunique`), no de contar filas.
    """
    raise NotImplementedError


def principal():
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas["anio"] = ventas["fecha"].dt.year

    por_2025 = ventas_por_canal(ventas, 2025)
    por_2024 = ventas_por_canal(ventas, 2024)

    st.title("Ventas de 2025 por canal, frente a 2024")

    # TODO: un indicador por canal con su importe y su diferencia.
    raise NotImplementedError

    # TODO: una tabla con pedidos, importe y cuota de cada canal, con el
    # importe en euros (NumberColumn) y la cuota como barra (ProgressColumn).
    raise NotImplementedError


principal()