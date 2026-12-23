"""Práctica: el botón que recuerda.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 03-widgets-entrada/practicas/practica_1/app.py

La app calcula las ventas de la semana y las guarda en el estado de la sesión:
el botón de calcular está apagado hasta que cargas los datos, y el resultado
sigue en pantalla cuando cambias de canal.

Comprueba con los datos de Brújula:

- Al abrir, el aviso dice que faltan los datos y no hay indicadores.
- Pulsa Cargar los datos: aparece el botón de calcular encendido.
- Pulsa Calcular el total: los indicadores dicen 2.449 € y 39 líneas.
- Cambia la ciudad a Valencia y vuelve a calcular: 1.268 € y 20 líneas.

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


def euros(valor: float) -> str:
    """Devuelve el importe con separador de miles español, sin céntimos."""
    return f"{valor:,.0f} €".replace(",", ".")


def principal() -> None:
    st.title("Ventas de la semana")

    # TODO: una marca en st.session_state que diga si los datos están cargados.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un botón Cargar los datos que lea ventas_semana.csv, lo guarde en
    # la sesión y ponga la marca a True.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un desplegable con las ciudades, con Madrid marcado al abrir.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un botón Calcular el total, apagado hasta que la marca valga True.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: si la marca vale True, calcula el importe de la ciudad elegida y
    # muestra dos indicadores: las ventas y el número de líneas.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
