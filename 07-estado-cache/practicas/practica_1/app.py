"""Práctica: la lista que sobrevive.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 07-estado-cache/practicas/practica_1/app.py

La app marca productos para revisarlos y los guarda en el estado de la sesión.

Comprueba con los datos de Brújula:

- Al abrir, el caption dice 0 marcados y la lista está vacía.
- Pulsa Marcar y el caption dice 1 marcado.
- Cambia la ciudad: el marcado sigue ahí, porque vive en la sesión.
- Pulsa Vaciar y vuelve a 0.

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


def principal() -> None:
    st.title("Productos para revisar")

    # TODO: crea la lista de marcados en st.session_state la primera vez.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un desplegable con las ciudades, con Madrid al abrir, y otro con
    # los productos de esa ciudad.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un botón Marcar que añada el producto elegido a la lista.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un caption que diga cuántos hay marcados.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un botón Vaciar que deje la lista en cero.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un expander Ver la lista con lo que hay marcado.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
