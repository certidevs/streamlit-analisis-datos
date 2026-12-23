"""Práctica: los filtros del panel.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 03-widgets-entrada/practicas/practica_3/app.py

La app filtra las ventas de los dos años por canal, por categorías y por un
importe mínimo, y avisa cuando la combinación no deja líneas.

Comprueba con los datos de Brújula:

- Al abrir, el canal es Web y las seis categorías están marcadas: 489.198 € y
  3.380 pedidos.
- Deja solo Mochilas: 73.107 € y 976 pedidos.
- Con Mochilas y el canal en Todos: 132.926 € y 1.748 pedidos.
- Vuelve a marcar las seis categorías y el canal Web: 489.198 € y 3.380 pedidos.
- Sube el importe mínimo a 400: aparece el aviso de que no queda nada.

La explicación paso a paso está en las lecciones del módulo. La solución está
en soluciones/practica_3/app.py.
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
    st.title("Ventas por canal y categoría")

    # TODO: lee ventas.csv y guárdalo en ventas.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un desplegable Canal con Web, App, Tienda y Todos, y Web marcado al abrir.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: una selección múltiple con las categorías del fichero, todas
    # marcadas al abrir.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un deslizante de importe mínimo por línea, de 0 a 400 y con valor
    # inicial 0.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: la máscara que junta las tres condiciones: canal, categorías y
    # importe mínimo. Con Todos no se filtra por canal.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: si no queda ninguna línea, un aviso y la ejecución se para.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: dos indicadores, las ventas y los pedidos, y una tabla con las
    # primeras 50 líneas, sin el índice.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
