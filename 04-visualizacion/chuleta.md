# Chuleta: los gráficos

Las filas usan tres datos: `df`, las ventas de Brújula con su columna `importe`;
`s`, esa misma columna; y `puntos`, una tabla con `ciudad`, `lat`, `lon` y
`pedidos`. La explicación de cada uno está en las lecciones del curso.

## Los gráficos de Streamlit

| Función | Qué hace |
|---|---|
| `st.line_chart(s)` | Una línea; con un DataFrame, una por columna numérica |
| `st.line_chart(df, x="fecha", y="importe")` | Con los ejes elegidos; `x_label` y `y_label` ponen los títulos |
| `st.bar_chart(df.groupby("categoria")["importe"].sum(), horizontal=True)` | Barras; apila si hay varias series, `stack=False` las junta |
| `st.area_chart(df.pivot_table(index="categoria", columns="canal", values="importe", aggfunc="sum"))` | Área; una columna por canal |
| `st.scatter_chart(df.groupby("pedido_id").agg(unidades=("unidades", "sum"), importe=("importe", "sum")), x="unidades", y="importe")` | Puntos; `size` y `color` aceptan otras columnas |
| `st.map(puntos, latitude="lat", longitude="lon", size="pedidos")` | Un mapa de puntos, rápido y sin configurar |

## Matplotlib y Seaborn

| Función | Qué hace |
|---|---|
| `fig, ax = plt.subplots(figsize=(8, 4))` | Una figura vacía con sus ejes; siempre explícita |
| `ax.barh(etiquetas, valores)` | Barras horizontales; `ax.bar_label(barras, fmt="%.0f")` pone los números |
| `st.pyplot(figm)` | Dibuja la figura en la app |
| `plt.close(figm)` | Libera la memoria; sin él, cada ejecución deja una figura |
| `sns.boxplot(data=df, x="categoria", y="importe", ax=ax)` | Caja y bigotes de una columna por grupo |
| `sns.heatmap(df[["unidades", "precio", "importe"]].corr(), annot=True, fmt=".2f", ax=ax)` | La matriz de correlación, con los números |
| `sns.countplot(data=df, x="canal", hue="categoria", ax=ax)` | Recuentos, coloreados por otra columna |

## Plotly y Altair

| Función | Qué hace |
|---|---|
| `px.bar(df, x="categoria", y="importe")` | Un gráfico en una línea; `color`, `labels` y `title` arreglan el aspecto |
| `st.plotly_chart(fig)` | Dibuja la figura de Plotly, con su zoom y su etiqueta |
| `go.Figure(go.Bar(x=df["categoria"], y=df["importe"]))` | El mismo gráfico, controlando cada trazo |
| `make_subplots(rows=2, cols=1, shared_xaxes=True)` | Varios gráficos en un lienzo; luego `fig.add_trace(..., row=1, col=1)` |
| `st.altair_chart(alt.Chart(df).mark_bar().encode(x="categoria", y="importe"))` | Altair declara el gráfico; `use_container_width` va en el chart |
| `alt.selection_point(fields=["categoria"], on="click")` | Una selección; con `on_select="rerun"` vuelve al script |
| `st.graphviz_chart("digraph { a -> b }")` | Un grafo de pasos, escrito en el idioma de Graphviz |

## Tres reglas que ahorran errores

| Regla | Motivo |
|---|---|
| Ordena las categorías antes de dibujar (`sort_values`) | Los gráficos de barras sin orden obligan a buscar el número más alto |
| Cierra la figura con `plt.close(fig)` | Streamlit ejecuta el script en cada interacción y las figuras se acumulan |
| El eje empieza en cero en las barras | Un eje recortado exagera las diferencias que no existen |
