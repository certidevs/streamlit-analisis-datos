"""Solución de la práctica 2: la ficha del importe.

Ejecuta la misma app que practica_2/app.py, con los TODO resueltos:

    uv run streamlit run 02-elementos-texto/practicas/soluciones/practica_2/app.py
"""

import streamlit as st


def principal() -> None:
    st.title("Cómo se calcula el importe")

    st.markdown(
        "Una línea de venta vale sus unidades por su precio, menos el "
        "descuento que se le haya aplicado."
    )

    st.latex(r"I = u \times p \times (1 - d)")

    st.code(
        """
ventas["importe"] = ventas["unidades"] * ventas["precio"] * (1 - ventas["descuento"])
""",
        language="python",
        line_numbers=True,
    )

    st.info("Comprueba el importe antes de compartir el panel: se recalcula en cada ejecución.")


principal()
