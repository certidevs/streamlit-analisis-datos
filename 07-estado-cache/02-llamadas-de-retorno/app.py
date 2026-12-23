import streamlit as st

PRECIO_UNITARIO = 12.5


def calcular_total() -> None:
    st.session_state.total = PRECIO_UNITARIO * st.session_state.cantidad


def registrar_cambio(nombre: str, valor=None) -> None:
    if "historial" not in st.session_state:
        st.session_state.historial = []
    valor = valor if valor is not None else st.session_state.get(nombre, "-")
    st.session_state.historial.append(f"{nombre} vale {valor}")


st.title("Total del pedido")
st.caption(f"Precio por unidad: {PRECIO_UNITARIO:.2f} €")

cantidad = st.number_input(
    "Cuadernos", min_value=1, value=2, key="cantidad", on_change=calcular_total
)

total = st.session_state.get("total", PRECIO_UNITARIO * cantidad)
st.metric("Total", f"{total:.2f} €")

st.divider()

canal = st.selectbox(
    "Canal",
    ["Web", "App", "Tienda"],
    key="canal",
    on_change=registrar_cambio,
    args=("canal",),
)
descuento = st.slider(
    "Descuento", 0, 50, 0, key="descuento", on_change=registrar_cambio, args=("descuento",)
)

with st.expander("Historial de cambios"):
    for cambio in st.session_state.get("historial", []):
        st.write(cambio)
