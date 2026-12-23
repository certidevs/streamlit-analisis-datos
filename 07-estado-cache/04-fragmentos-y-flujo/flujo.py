import streamlit as st

st.title("Volver a empezar y parar")

if "guardado" not in st.session_state:
    st.session_state.guardado = False

if st.button("Guardar el informe", type="primary"):
    st.session_state.guardado = True
    st.rerun()

if st.session_state.guardado:
    st.success("Informe guardado.")

st.divider()

st.subheader("Un cálculo que no debe seguir sin datos")
ciudad = st.selectbox("Ciudad", ["Elige una ciudad", "Madrid", "Valencia"])

if ciudad == "Elige una ciudad":
    st.info("Elige una ciudad para ver el detalle.")
    st.stop()

st.write(f"Detalle de {ciudad}.")
