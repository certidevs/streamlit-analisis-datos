from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

# Las coordenadas son las del centro de cada ciudad, aproximadas.
COORDENADAS = {
    "Madrid": (40.4168, -3.7038),
    "Barcelona": (41.3874, 2.1686),
    "Valencia": (39.4699, -0.3763),
    "Sevilla": (37.3891, -5.9845),
    "Bilbao": (43.2630, -2.9350),
    "Granada": (37.1773, -3.5986),
    "Málaga": (36.7213, -4.4213),
    "Zaragoza": (41.6488, -0.8891),
    "A Coruña": (43.3623, -8.4115),
    "Oviedo": (43.3619, -5.8494),
}


def pedidos_por_ciudad() -> pd.DataFrame:
    """Los pedidos de cada ciudad, con su latitud y su longitud."""
    ventas = pd.read_csv(DATOS / "ventas.csv")
    pedidos = ventas.groupby("ciudad")["pedido_id"].nunique().reset_index(name="pedidos")
    pedidos["lat"] = pedidos["ciudad"].map(lambda c: COORDENADAS[c][0])
    pedidos["lon"] = pedidos["ciudad"].map(lambda c: COORDENADAS[c][1])
    return pedidos


st.title("Dónde se compra")

pedidos = pedidos_por_ciudad()
canal = st.selectbox("Canal", ["Todos", "Web", "App", "Tienda"])

if canal != "Todos":
    ventas = pd.read_csv(DATOS / "ventas.csv")
    pedidos = (
        ventas[ventas["canal"] == canal]
        .groupby("ciudad")["pedido_id"]
        .nunique()
        .reset_index(name="pedidos")
    )
    pedidos["lat"] = pedidos["ciudad"].map(lambda c: COORDENADAS[c][0])
    pedidos["lon"] = pedidos["ciudad"].map(lambda c: COORDENADAS[c][1])

st.map(pedidos, latitude="lat", longitude="lon", size="pedidos", zoom=4)
st.caption("El tamaño del punto es proporcional al número de pedidos.")

with st.expander("Ver los datos del mapa"):
    st.dataframe(pedidos.sort_values("pedidos", ascending=False), hide_index=True)
