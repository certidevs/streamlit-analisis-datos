"""Práctica: el chat de la tienda.

Rellena el código donde pone `TODO` y ejecuta:

    uv run streamlit run 08-multimedia-avanzado/practicas/practica_2/app.py

La app conversa con quien usa el panel y contesta con los datos de Brújula. La
respuesta está escrita a mano: no llama a ningún modelo.

Comprueba con los datos de Brújula:

- Al abrir, el caption dice 0 mensajes y no hay conversación.
- Escribe canal: la respuesta dice que Web es el canal con más venta.
- Escribe ciudad: la respuesta dice Madrid.
- Escribe cualquier otra cosa: sale la respuesta de reserva.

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


def principal() -> None:
    # TODO: una función responder(pregunta) que devuelva un texto. Con la
    # palabra canal dice qué canal vende más; con ciudad, qué ciudad compra
    # más; con lo demás, la respuesta de reserva.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    st.title("Pregunta por las ventas")

    # TODO: el historial en st.session_state, vacío la primera vez.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: pinta los mensajes guardados, cada uno con su rol.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: captura la pregunta con st.chat_input, guárdala, pinta la respuesta
    # y guárdala también.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")

    # TODO: un caption con el número de mensajes de la conversación.
    raise NotImplementedError("Falta resolver un TODO de esta práctica")


principal()
