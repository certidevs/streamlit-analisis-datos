import streamlit as st

CORREOS_PERMITIDOS = ["ana@ejemplo.es", "luis@ejemplo.es"]

if "usuario" not in st.session_state:
    st.session_state.usuario = None

if st.session_state.usuario is None:
    st.title("Acceso al panel")
    correo = st.text_input("Correo", placeholder="nombre@ejemplo.es")
    if st.button("Entrar", type="primary"):
        if correo.strip() in CORREOS_PERMITIDOS:
            st.session_state.usuario = correo.strip()
            st.rerun()
        else:
            st.error("Ese correo no está en la lista.")
    st.stop()

st.title("Panel privado")
st.write(f"Sesión de {st.session_state.usuario}")

if st.button("Cerrar sesión"):
    st.session_state.usuario = None
    st.rerun()

st.caption(
    "El patrón es el mismo con st.user: comprobar antes de dibujar y st.stop() "
    "si no hay sesión."
)
