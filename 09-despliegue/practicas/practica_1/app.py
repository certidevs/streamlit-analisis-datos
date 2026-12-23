"""Práctica: el panel privado.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 09-despliegue/practicas/practica_1/app.py

La app pide un correo, comprueba si está en la lista y solo entonces enseña el
panel. Es el patrón del guard, con una sesión simulada.

Comprueba con los datos de Brújula:

- Al abrir se pide el correo y no hay título de panel.
- Escribe ana@ejemplo.es y pulsa Entrar: aparece el panel con su correo.
- Con otro correo, sale el error y el panel no aparece.
- Pulsa Cerrar sesión: vuelve a pedir el correo.

La explicación paso a paso está en las lecciones del módulo. La solución está
en soluciones/practica_1/app.py.
"""

import streamlit as st

CORREOS_PERMITIDOS = ["ana@ejemplo.es", "luis@ejemplo.es"]


def principal() -> None:
    # TODO: la sesión en st.session_state, sin usuario la primera vez.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: si no hay usuario, un campo de correo, un botón Entrar y la
    # comprobación: si el correo no está en la lista, un error; si lo está,
    # guárdalo en la sesión y vuelve a ejecutar.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: si no hay usuario, para la ejecución con st.stop().
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: el título del panel, quién ha entrado y un botón Cerrar sesión que
    # borre el usuario y vuelva a ejecutar.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
