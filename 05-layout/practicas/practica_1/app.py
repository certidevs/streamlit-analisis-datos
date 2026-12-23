"""Práctica: el panel en dos columnas.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 05-layout/practicas/practica_1/app.py

La app deja los filtros en una columna estrecha y el resultado en una ancha.

Comprueba con los datos de Brújula:

- Al abrir, Madrid está marcado y los tres canales también: 197.410 € y
  2.843 líneas.
- Deja solo Web: 110.613 € y 1.620 líneas.
- Desmarca Madrid: aparece el aviso de que falte la selección.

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
    # TODO: lee ventas.csv y guárdalo en ventas.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: dos columnas de anchura 1 y 3, alineadas por arriba.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: en la columna estrecha, una selección múltiple con las ciudades y
    # con Madrid marcado al abrir.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: si no se ha marcado ninguna ciudad, un aviso y la ejecución se para.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: en la columna ancha, un título, dos indicadores con las ventas y
    # las líneas de la selección, y un gráfico de barras por canal.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
