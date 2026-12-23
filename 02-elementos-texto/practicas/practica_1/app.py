"""Práctica: el informe de la semana.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 02-elementos-texto/practicas/practica_1/app.py

La app escribe un informe de una semana de ventas: su título, su fuente, un
mensaje que cambia según los datos y el detalle dentro de un bloque plegable.

Comprueba con los datos de Brújula:

- El título dice Informe de la semana.
- La nota al pie dice 141 líneas.
- El mensaje verde dice Datos cargados: 141 líneas.
- El detalle plegable trae las 141 filas, con la ciudad y el importe.
- El importe total que escribe la app es 8.717 €.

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
    st.title("Informe de la semana")

    # TODO: lee ventas_semana.csv y guárdalo en ventas.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: una nota al pie (st.caption) que diga cuántas líneas hay.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: si hay líneas, un mensaje de éxito con el número de líneas;
    # si no hay ninguna, un mensaje de error y la ejecución se para.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    st.write(f"El importe total es {euros(ventas['importe'].sum())}.")

    # TODO: un bloque plegable titulado Ver el detalle con la tabla de ventas,
    # solo con las columnas ciudad e importe, y sin el índice.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
