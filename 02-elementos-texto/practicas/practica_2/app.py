"""Práctica: la ficha del importe.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 02-elementos-texto/practicas/practica_2/app.py

La app escribe una ficha técnica: explica cómo se calcula el importe, muestra
la fórmula, el código que la aplica y un aviso final.

Comprueba con los datos de Brújula:

- El título dice Cómo se calcula el importe.
- Hay una fórmula y un bloque de código con número de línea.
- El bloque de código menciona la columna importe.
- El aviso al final empieza por Comprobar.

La explicación paso a paso está en las lecciones del módulo. La solución está
en soluciones/practica_2/app.py.
"""

import streamlit as st


def principal() -> None:
    st.title("Cómo se calcula el importe")

    # TODO: un párrafo de Markdown que explique con tus palabras cómo se
    # pasa de unidades, precio y descuento al importe de la línea.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: una fórmula centrada (st.latex) con el importe de una línea.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un bloque de código en Python, numerado, que multiplique las
    # tres columnas del DataFrame ventas para obtener importe.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un mensaje informativo que empiece por Comprobar y diga que el
    # importe se recalcula en cada ejecución.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
