# Chuleta: los widgets y su valor

Los controles vistos en el módulo, con lo que devuelve cada uno. La explicación
paso a paso está en las lecciones del curso.

## Elegir y escribir

| Widget | Qué devuelve |
|---|---|
| `st.selectbox("Etiqueta", opciones, index=0)` | La opción elegida, un valor suelto |
| `st.multiselect("Etiqueta", opciones)` | Una lista con las opciones elegidas |
| `st.segmented_control("Etiqueta", opciones, selection_mode="multi")` | Una lista; vacía si no se marca ninguna |
| `st.date_input("Etiqueta", value=(desde, hasta))` | Una tupla `(desde, hasta)`; al elegir puede venir de una sola fecha |
| `st.text_input("Etiqueta")` | El texto escrito |
| `st.toggle("Etiqueta")` | `True` o `False` |
| `st.slider("Etiqueta", 0, 100)` | Un número o una tupla, si pide dos |
| `st.button("Etiqueta")` | `True` en la ejecución del clic |

## Mostrar

| Función | Qué hace |
|---|---|
| `st.metric("Nombre", valor, delta, delta_color="inverse")` | Un indicador; `inverse` pinta en rojo lo que sube |
| `st.dataframe(df, hide_index=True, column_config={...})` | Una tabla ordenable |
| `st.column_config.NumberColumn(format="%.0f €")` | Un número con formato |
| `st.column_config.ProgressColumn(min_value=0, max_value=100)` | Una barra dentro de un rango |
| `st.bar_chart(serie)` / `st.line_chart(df, x=..., y=...)` | Gráficos rápidos |
| `st.plotly_chart(fig)` | Una figura de Plotly |
| `st.tabs(["Una", "Dos"])` | Pestañas; todas se calculan, solo se ve una |
| `st.expander("Título")` | Un bloque que se abre con un clic |
| `st.container(border=True)` | Un recuadro que agrupa lo que contiene |
| `st.columns(3)` / `st.sidebar.` | Reparto en columnas / barra lateral |
| `st.set_page_config(page_title=..., layout="wide")` | Título de la pestaña y ancho completo |
| `st.info(...)` + `st.stop()` | Un aviso y la ejecución se detiene ahí |

## Dos reglas que ahorran errores

| Regla | Motivo |
|---|---|
| Comprueba el valor antes de usarlo (`if not canales or len(rango) != 2`) | Un widget a medio elegir devuelve menos valores de los que el código espera |
| El texto de la persona va como parámetro, nunca dentro de una consulta | Un apóstrofo puede romper la consulta o cambiar lo que devuelve |