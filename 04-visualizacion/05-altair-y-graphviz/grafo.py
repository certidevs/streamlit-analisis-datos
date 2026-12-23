import streamlit as st

st.title("Cómo llega el dato al gráfico")

st.graphviz_chart(
    """
digraph flujo {
    rankdir=LR;
    node [shape=box, style=rounded];
    csv [label="datos/ventas.csv"];
    filtro [label="filtro por canal"];
    suma [label="suma por categoría"];
    grafico [label="st.bar_chart"];
    csv -> filtro -> suma -> grafico;
}
"""
)

st.caption("Un grafo explica el orden de los pasos mejor que un párrafo.")
