import streamlit as st

st.title("¿Te ha servido el panel?")

pulgares = st.feedback("thumbs")
if pulgares == 1:
    st.success("Gracias por decirnos que sí.")
elif pulgares == 0:
    st.info("Lo revisamos y mejoramos.")

estrellas = st.feedback("stars")
if estrellas is not None:
    st.write(f"Has puesto {estrellas + 1} de 5 estrellas.")

if "valoraciones" not in st.session_state:
    st.session_state.valoraciones = []

if pulgares is not None:
    st.session_state.valoraciones.append(pulgares)

st.caption(f"Valoraciones registradas en esta sesión: {len(st.session_state.valoraciones)}")
