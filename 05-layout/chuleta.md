# Chuleta: layout

Las funciones del módulo 5 en una tabla. La explicación de cada una está en las
lecciones del curso.

## Repartir el ancho

| Función | Qué hace |
|---|---|
| `st.columns(3)` | Tres columnas iguales; devuelve las columnas, una por cada una |
| `st.columns([1, 3], vertical_alignment="top")` | Una columna estrecha para los filtros y otra ancha para el resultado |
| `st.columns(3, gap="small")` | Menos aire entre columnas; también `"medium"` y `"large"` |
| `st.grid(columns="auto", min_column_width=220)` | Reparte las tarjetas sola según el ancho de la ventana |
| `st.container(border=True)` | Un recuadro que agrupa lo que se escribe dentro |
| `st.sidebar.header("Filtros")` | Escribe en la barra lateral, sin abrir un `with` |
| `st.empty()` | Un hueco que se rellena o se limpia más tarde |
| `st.space("medium")` | Aire vertical; también `"small"`, `"large"` o píxeles |
| `st.divider()` | Una línea que separa secciones |

## Esconder y preguntar

| Función | Qué hace |
|---|---|
| `st.tabs(["Por mes", "Por categoría"])` | Pestañas; todas se calculan y solo se ve una |
| `st.expander("Ver el detalle")` | Un bloque cerrado que se abre con un clic |
| `st.expander("Detalle", expanded=True)` | Abierto desde el principio |
| `st.popover("Cómo se calcula")` | Una ventana pequeña junto al botón |
| `st.form("filtros")` | Los controles se envían todos a la vez, con `st.form_submit_button` |
| `@st.dialog("¿Seguro?")` | Un decorator: la función siguiente se abre como diálogo |

## Tres reglas que ahorran errores

| Regla | Motivo |
|---|---|
| Escribe dentro de la columna con `with col:` | Sin el `with`, el contenido va a la columna de al lado o a ninguna |
| Las pestañas se calculan todas | Lo caro, dentro de la pestaña que se abre poco, con caché |
| El diálogo se confirma con un botón dentro | Cerrar la ventana no tiene por qué significar sí |
