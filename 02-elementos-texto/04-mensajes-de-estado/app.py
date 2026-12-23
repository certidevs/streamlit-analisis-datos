import streamlit as st

st.title("Los cuatro mensajes")

st.success("Todo ha ido bien.")
st.info("El cálculo puede tardar unos segundos.")
st.warning("Hay 12 precios sin descuento aplicado.")
st.error("No se ha podido leer el fichero ventas.csv.")

st.divider()

st.subheader("El mismo mensaje, con la traza del error")
try:
    raise ValueError("La columna importe no está en el fichero")
except ValueError as error:
    st.exception(error)

st.divider()

st.subheader("Un aviso que se puede cerrar")
with st.expander("Ver el detalle"):
    st.write("1. Faltan 12 descuentos.")
    st.write("2. Hay 3 líneas con unidades a cero.")
