"""Práctica: un filtro con aviso.

Rellena el código donde pone `raise NotImplementedError`, guarda y ejecuta:

    uv run streamlit run app.py

La app filtra las ventas de Brújula por ciudad. Si no se elige ninguna, debe
mostrar un mensaje y detenerse, en lugar de un cero que parece una cifra real.

Comprueba con los datos de Brújula:

- Con todas las ciudades: 866.688 € y 6.043 pedidos.
- Elige solo Madrid: 197.410 € y 1.349 pedidos.
- Quita todas las ciudades: un mensaje y ningún indicador.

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

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

# TODO 1: un multiselect de ciudades en la barra lateral, con todas marcadas
# al abrir la página.

# TODO 2: si no se elige ninguna ciudad, escribe un aviso con st.info y
# detén la app con st.stop().

# TODO 3: quédate con las filas de las ciudades elegidas y muestra dos
# indicadores: Ventas y Pedidos. Los pedidos salen de contar los números de
# pedido distintos (nunique), no de contar filas.
raise NotImplementedError("TODO: el filtro de ciudades")

st.title("Ventas por ciudad")