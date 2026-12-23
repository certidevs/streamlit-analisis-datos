"""Solución de la práctica 2: el chat de la tienda.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 08-multimedia-avanzado/practicas/soluciones/practica_2/app.py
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


@st.cache_data
def ventas() -> pd.DataFrame:
    return pd.read_csv(DATOS / "ventas.csv")


def responder(pregunta: str) -> str:
    """Respuesta escrita a mano, sin llamar a ningún modelo."""
    lower = pregunta.lower()
    if "canal" in lower:
        por_canal = ventas().groupby("canal")["importe"].sum().sort_values(ascending=False)
        return f"El canal con más venta es {por_canal.index[0]}."
    if "ciudad" in lower:
        por_ciudad = ventas().groupby("ciudad")["importe"].sum().sort_values(ascending=False)
        return f"La ciudad que más compra es {por_ciudad.index[0]}."
    return "Pregunta por canal o por ciudad."


def principal() -> None:
    st.title("Pregunta por las ventas")

    if "mensajes" not in st.session_state:
        st.session_state.mensajes = []

    for mensaje in st.session_state.mensajes:
        with st.chat_message(mensaje["role"]):
            st.write(mensaje["content"])

    if pregunta := st.chat_input("Pregunta por las ventas"):
        st.session_state.mensajes.append({"role": "user", "content": pregunta})
        with st.chat_message("user"):
            st.write(pregunta)

        respuesta = responder(pregunta)
        st.session_state.mensajes.append({"role": "assistant", "content": respuesta})
        with st.chat_message("assistant"):
            st.write(respuesta)

    st.caption(f"{len(st.session_state.mensajes)} mensajes en la conversación.")


principal()
