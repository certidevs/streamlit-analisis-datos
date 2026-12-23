import streamlit as st

st.set_page_config(
    page_title="Panel de Brújula",
    layout="wide",
    initial_sidebar_state="expanded",
)

tema = st.segmented_control(
    "Tema", ["light", "dark"], default="light", key="tema"
)
color = st.color_picker("Color principal", "#FF4B4B", key="color")

st.title("El aspecto de la app")
st.caption(
    "El config.toml fija el tema al arrancar; set_page_config y los widgets se "
    "aplican en cada ejecución."
)

st.metric("Ventas", "866.688 €")
st.metric("Pedidos", "6.043")

st.badge(f"Tema {tema}", color="blue" if tema == "light" else "violet")
st.progress(0.6, text=f"Color elegido: {color}")

st.write("Un botón con el color del tema:")
st.button("Aplicar", type="primary")
