import streamlit as st


@st.dialog("¿Seguro que quieres borrar la selección?")
def confirmar_borrado() -> None:
    st.write(f"Se borrarán {st.session_state.get('seleccion', 0)} líneas.")
    col1, col2 = st.columns(2)
    if col1.button("Borrar", type="primary"):
        st.session_state.seleccion = 0
        st.rerun()
    if col2.button("Cancelar"):
        st.rerun()


st.title("Borrar con confirmación")

seleccion = st.slider("Líneas seleccionadas", 0, 141, 39)
st.session_state.seleccion = seleccion

if st.button("Borrar la selección"):
    confirmar_borrado()

st.metric("Quedan por borrar", st.session_state.seleccion)

st.caption("El diálogo se abre encima de la página y no cambia el fondo.")
