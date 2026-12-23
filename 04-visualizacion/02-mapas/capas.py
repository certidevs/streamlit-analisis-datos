from pathlib import Path

import pandas as pd
import pydeck as pdk
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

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

# Las coordenadas son las del centro de cada ciudad, aproximadas.
ventas = pd.read_csv(DATOS / "ventas.csv")
pedidos = ventas.groupby("ciudad")["pedido_id"].nunique().reset_index(name="pedidos")
pedidos["lat"] = pedidos["ciudad"].map(lambda ciudad: COORDENADAS[ciudad][0])
pedidos["lon"] = pedidos["ciudad"].map(lambda ciudad: COORDENADAS[ciudad][1])

st.title("Mapa con capas y etiqueta")

capa = pdk.Layer(
    "ScatterplotLayer",
    data=pedidos,
    get_position=["lon", "lat"],
    get_radius="pedidos",
    radius_scale=2,
    radius_min_pixels=6,
    get_fill_color=[31, 119, 180, 180],
    pickable=True,
)

etiqueta = pdk.Layer(
    "TextLayer",
    data=pedidos,
    get_position=["lon", "lat"],
    get_text="ciudad",
    get_size=14,
    get_color=[40, 40, 40],
)

st.pydeck_chart(
    pdk.Deck(
        layers=[capa, etiqueta],
        initial_view_state=pdk.ViewState(
            latitude=pedidos["lat"].mean(),
            longitude=pedidos["lon"].mean(),
            zoom=4,
        ),
        tooltip={"text": "{ciudad}\nPedidos: {pedidos}"},
    )
)

st.caption("Con Pydeck se controlan las capas: radios, colores y textos.")
