"""Práctica: la hora de la lectura.

Rellena el código donde pone el TODO, guarda y ejecuta:

    uv run streamlit run app.py

La app lee las ventas de un año y escribe la hora de la lectura. Con un
decorador de caché, un año ya leído no se vuelve a leer.

Comprueba con los datos de Brújula:

- Abre la app con 2024 elegido y fíjate en la hora.
- Cambia a 2025: la hora es nueva, porque 2025 todavía no se ha leído.
- Vuelve a 2024: la hora debe ser la de la primera lectura. Si cambia, la
  caché no está puesta.

En el curso la explicación paso a paso está en las lecciones del módulo.
La solución está en soluciones/practica_2/app.py.
"""

import time
from datetime import datetime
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


# TODO: pon encima de esta función el decorador @st.cache_data, para que un
# año ya leído no se vuelva a leer mientras la entrada siga viva.
def cargar_ventas(anio):
    time.sleep(1)
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    leido = datetime.now().strftime("%H:%M:%S")
    return ventas[ventas["fecha"].dt.year == anio], leido


anio = st.selectbox("Año", [2024, 2025])
ventas, leido = cargar_ventas(anio)

st.title("Ventas de Brújula")
st.metric("Líneas de venta", len(ventas))
st.caption(f"Datos leídos a las {leido}")