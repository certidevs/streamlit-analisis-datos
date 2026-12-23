from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


@st.cache_data
def ventas() -> pd.DataFrame:
    return pd.read_csv(DATOS / "ventas.csv")


def responder(pregunta: str) -> str:
    """Respuesta escrita a mano: no llama a ningún modelo ni gasta saldo."""
    datos = ventas()
    lower = pregunta.lower()

    if "canal" in lower:
        por_canal = datos.groupby("canal")["importe"].sum().sort_values(ascending=False)
        mejor = por_canal.index[0]
        return (
            f"El canal con más venta es {mejor}, con "
            f"{por_canal.iloc[0]:,.0f} €.".replace(",", ".")
        )

    if "ciudad" in lower:
        por_ciudad = datos.groupby("ciudad")["importe"].sum().sort_values(ascending=False)
        return f"La ciudad que más compra es {por_ciudad.index[0]}."

    if "categor" in lower:
        por_categoria = datos.groupby("categoria")["importe"].sum().sort_values(ascending=False)
        return f"La categoría que más vende es {por_categoria.index[0]}."

    return (
        "Pregunta por canal, ciudad o categoría. Respondo con los datos de "
        "Brújula, sin llamar a ningún modelo."
    )


st.title("Asistente de análisis")
st.caption("Escribe una consulta: la respuesta sale de los datos, no de una API.")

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

if st.session_state.mensajes and st.button("Limpiar la conversación"):
    st.session_state.mensajes = []
    st.rerun()
