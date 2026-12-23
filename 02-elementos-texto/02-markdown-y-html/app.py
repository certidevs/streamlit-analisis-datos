import streamlit as st

st.title("Texto con formato")

st.markdown("**Negrita**, *cursiva*, ~~tachado~~ y `codigo` en línea.")

st.markdown("## Un encabezado escrito dentro de Markdown")
st.markdown(
    """
- Ventas
  - Web
  - App
- Tienda

1. Cargar los datos
2. Filtrar la semana
3. Sumar el importe
"""
)

st.markdown("> Los datos no mienten, pero una gráfica mal escrita sí engaña.")
st.markdown("[Documentación oficial de Streamlit](https://docs.streamlit.io)")

st.subheader("Una tabla escrita a mano")
st.markdown(
    """
| Tecnología | Curva de aprendizaje | Ideal para |
|---|---|---|
| Streamlit | Baja | Prototipos y paneles |
| Plotly | Media | Gráficas interactivas |
| Flask | Alta | Aplicaciones web completas |
"""
)

st.subheader("El mismo contenido, en Markdown multilínea")
st.markdown(
    """
### Cómo se lee este panel

1. **Elige el canal** en el panel lateral.
2. **Revisa el importe** antes de compartirlo.

> Los datos se actualizan cada noche.
"""
)
