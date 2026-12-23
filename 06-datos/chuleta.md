# Chuleta: tablas, métricas y conexiones

Las filas usan `df`, las ventas de Brújula. La explicación de cada una está en
las lecciones del curso.

## Mostrar

| Función | Qué hace |
|---|---|
| `st.dataframe(df, hide_index=True, height=320)` | Tabla ordenable, sin el índice y con altura fija |
| `st.dataframe(df, column_order=["fecha", "importe"])` | Solo esas columnas y en ese orden |
| `st.dataframe(df.head(5), on_select="rerun", selection_mode="multi-row")` | La tabla devuelve las filas elegidas |
| `st.dataframe(df, column_config={"importe": st.column_config.NumberColumn("Importe", format="%.2f €")})` | El importe con su formato, sin tocar el DataFrame |
| `st.table(df.head(5))` | Tabla estática: sin orden, sin filtro y con su ancho de papel |
| `st.json({"anio": 2025})` | Un diccionario o una lista, plegable |

## El tipo de cada columna

| Función | Qué pinta |
|---|---|
| `st.column_config.TextColumn("Producto", width="medium")` | Texto; también `max_chars` y `required` |
| `st.column_config.NumberColumn("Precio", format="%.2f €")` | Número con formato; `min_value` y `step` |
| `st.column_config.DateColumn("Fecha", format="DD/MM/YYYY")` | Fecha; con `DatetimeColumn`, la hora |
| `st.column_config.CheckboxColumn("Activo")` | Una casilla |
| `st.column_config.ProgressColumn("Margen", min_value=0, max_value=100)` | Una barra dentro del rango |
| `st.column_config.SelectboxColumn("Categoría", options=["A", "B"])` | Un desplegable dentro de la celda |
| `st.column_config.LinkColumn("Enlace", display_text="Ver")` | Un enlace, con el texto que se ve |

## Editar

| Función | Qué hace |
|---|---|
| `editado = st.data_editor(df, num_rows="fixed")` | Devuelve el DataFrame con los cambios; `editado.equals(df)` dice si algo cambió |
| `st.data_editor(df, num_rows="dynamic")` | Permite añadir y quitar filas |
| `st.column_config.NumberColumn("Código", disabled=True)` | Una columna que no se puede tocar |

## Medir y consultar

| Función | Qué hace |
|---|---|
| `st.metric("Ventas", "468.401 €", "+17.6 %")` | Un indicador con su comparación |
| `st.metric("Devoluciones", 12, delta_color="inverse")` | Lo que sube, en rojo |
| `duckdb.connect().execute("SELECT 1 AS uno").df()` | Una consulta SQL a un CSV, sin servidor |
| `duckdb.connect().execute("SELECT COUNT(*) AS filas FROM read_csv(?)", [csv]).df()` | Cuenta las filas de un CSV sin servidor |
| `duckdb.connect().execute("SELECT * FROM read_csv(?) WHERE producto ILIKE ?", [csv, "%Mochila%"]).df()` | El texto va como parámetro, nunca dentro de la consulta |

## Tres reglas que ahorran errores

| Regla | Motivo |
|---|---|
| Muestra las filas justas (`df.head(500)`), no todas | Una tabla de 12.638 filas pesa y tarda en pintarse |
| El formato va en `column_config`, no en el DataFrame | El DataFrame sigue sirviendo para calcular |
| El texto de la persona entra como parámetro | Un apóstrofo rompe la consulta o cambia lo que devuelve |
