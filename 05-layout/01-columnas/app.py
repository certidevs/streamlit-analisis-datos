from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


def euros(valor: float) -> str:
    return f"{valor:,.0f} €".replace(",", ".")


ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

col_filtros, col_resultado = st.columns([1, 3], vertical_alignment="top")

with col_filtros:
    st.subheader("Filtros")
    anio = st.selectbox("Año", ["Los dos años", "2024", "2025"])
    canal = st.segmented_control(
        "Canal", ["Web", "App", "Tienda"], selection_mode="multi", default=["Web"]
    )

with col_resultado:
    st.subheader("Resultado")
    datos = ventas if anio == "Los dos años" else ventas[ventas["fecha"].dt.year == int(anio)]
    if canal:
        datos = datos[datos["canal"].isin(canal)]

    col1, col2, col3 = st.columns(3, gap="small")
    col1.metric("Ventas", euros(datos["importe"].sum()))
    col2.metric("Pedidos", f"{datos['pedido_id'].nunique():,}".replace(",", "."))
    col3.metric(
        "Categoría top",
        datos.groupby("categoria")["importe"].sum().idxmax() if len(datos) else "Sin datos",
    )

    if len(datos) == 0:
        st.warning("Con esos filtros no queda ninguna línea.")
        st.stop()

    col_grafico, col_tabla = st.columns(2)
    with col_grafico:
        st.bar_chart(datos.groupby("categoria")["importe"].sum())
    with col_tabla:
        st.dataframe(
            datos.groupby("canal")["importe"].sum().round(2).reset_index(),
            hide_index=True,
        )
