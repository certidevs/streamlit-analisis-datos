"""Práctica: los filtros que se envían.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 07-estado-cache/practicas/practica_2/app.py

La app junta el canal y el importe mínimo en un formulario: nada se calcula
hasta que se pulsa Aplicar.

Comprueba con los datos de Brújula:

- Al abrir, el aviso dice que faltan los filtros aplicados y no hay indicadores.
- Pulsa Aplicar con Web y 0: 7.145 líneas y 489.198 €.
- Sube el importe mínimo a 200 y vuelve a aplicar: quedan menos líneas y el
  importe baja.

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
    st.title("Filtros aplicados")

    # TODO: un formulario llamado filtros con un desplegable de canal y un
    # deslizante de importe mínimo, de 0 a 300.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: si todavía no se ha pulsado Aplicar, un aviso y la ejecución se para.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: la máscara con el canal elegido y el importe mínimo.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: dos indicadores, las líneas y las ventas de lo que queda.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
