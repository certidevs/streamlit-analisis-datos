"""Práctica: el panel de una ciudad.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 01-introduccion-instalacion/practicas/practica_1/app.py

La app enseña una ciudad cada vez, con sus ventas de la semana, el número de
líneas vendidas y un gráfico de barras por canal.

Comprueba con los datos de Brújula:

- Al abrir, Madrid está elegido: 2.449 € y 39 líneas.
- Cambia a Valencia: 1.268 € y 20 líneas, y las barras cambian.

La explicación paso a paso está en las lecciones del módulo. La solución está
en soluciones/practica_1/app.py.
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


def ventas_semana() -> pd.DataFrame:
    """TODO: lee ventas_semana.csv de la carpeta datos."""
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


def euros(valor: float) -> str:
    """Devuelve el importe con separador de miles español, sin céntimos."""
    return f"{valor:,.0f} €".replace(",", ".")


def principal() -> None:
    st.title("Ventas de la semana por ciudad")

    # TODO: lee los datos con ventas_semana() y guarda el DataFrame en ventas.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: una lista con las ciudades sin repetir y en orden alfabético.
    ciudades = None
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un desplegable con las ciudades, con Madrid marcado al abrir.
    ciudad = None
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: quédate con las filas de la ciudad elegida y guárdalas en de_la_ciudad.
    de_la_ciudad = None
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    st.metric("Ventas de la ciudad", euros(de_la_ciudad["importe"].sum()))
    st.metric("Líneas vendidas", len(de_la_ciudad))

    # TODO: suma el importe por canal y dibuja un gráfico de barras.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
