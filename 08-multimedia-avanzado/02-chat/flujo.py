
import streamlit as st


def responder_por_fragmentos(pregunta: str):
    """Devuelve la respuesta palabra a palabra, como si viniera de fuera."""
    texto = (
        f"Has preguntado: {pregunta} "
        "Esta respuesta se ha generado en la propia app."
    )
    for palabra in texto.split():
        yield palabra + " "


st.title("La respuesta que llega por partes")

if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

for mensaje in st.session_state.mensajes:
    with st.chat_message(mensaje["role"]):
        st.write(mensaje["content"])

if pregunta := st.chat_input("Escribe aquí"):
    st.session_state.mensajes.append({"role": "user", "content": pregunta})
    with st.chat_message("user"):
        st.write(pregunta)

    with st.chat_message("assistant"):
        completa = st.write_stream(responder_por_fragmentos(pregunta))

    st.session_state.mensajes.append({"role": "assistant", "content": completa})

st.caption("st.write_stream devuelve el texto completo al terminar.")
