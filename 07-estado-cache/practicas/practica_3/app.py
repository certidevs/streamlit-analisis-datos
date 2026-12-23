"""Práctica: la caché que se nota.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 07-estado-cache/practicas/practica_3/app.py

La app lee el fichero de ventas con `@st.cache_data` y escribe la hora de la
lectura, para que se vea cuándo se vuelve a leer el fichero.

Comprueba con los datos de Brújula:

- Al abrir, la nota al pie dice la hora de la lectura y hay 6.903 líneas.
- Cambia el año a 2024: la hora cambia, porque se ha vuelto a leer.
- Vuelve a 2025: la hora es la de la primera lectura, la caché la sirvió.
- Pulsa Vaciar la caché y cambia de año otra vez: la hora cambia de nuevo.

La explicación paso a paso está en las lecciones del módulo. La solución está
en soluciones/practica_3/app.py.
"""

from pathlib import Path

import streamlit as st


def carpeta_datos() -> Path:
    """Sube desde esta carpeta hasta encontrar la carpeta datos del repo."""
    for carpeta in Path(__file__).resolve().parents:
        if (carpeta / "datos").is_dir():
            return carpeta / "datos"
    raise FileNotFoundError("No encuentro la carpeta datos: ejecuta datos/descargar.py")


DATOS = carpeta_datos()


def principal() -> None:
    # TODO: una función cargar(anio) con @st.cache_data que espere un segundo,
    # lea ventas.csv con la fecha convertida, y devuelva las filas de ese año
    # junto a la hora de la lectura.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    st.title("Cuándo se lee el fichero")

    # TODO: un desplegable de año con 2025 y 2024, con 2025 al abrir.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: llama a cargar con el año elegido.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un indicador con las líneas del año y una nota al pie con la hora
    # de la lectura.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un botón Vaciar la caché que llame a st.cache_data.clear().
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
