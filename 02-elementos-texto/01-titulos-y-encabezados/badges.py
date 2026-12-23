import streamlit as st

st.title("Etiquetas de estado")
st.caption("Un badge cabe en una línea y dice de un vistazo cómo va algo.")

st.badge("Nuevo", color="green")
st.badge("Revisión necesaria", color="red")
st.badge("En prueba", color="orange")
st.badge("Estable", color="blue")
st.badge("Experimental", color="violet")

st.divider()
st.subheader("Una etiqueta junto a su texto")
st.write("**Pedidos de hoy:** ")
st.badge("3 sin preparar", color="red")
