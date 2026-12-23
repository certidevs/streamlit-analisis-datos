# Chuleta: texto, código y mensajes

Las funciones del módulo 2 en una tabla. La explicación de cada una está en las
lecciones del curso.

## Escribir

| Función | Qué hace |
|---|---|
| `st.title("Ventas de la semana")` | El título grande, uno por página |
| `st.header("Resumen", divider="blue")` | Una sección con línea de color debajo |
| `st.subheader("Por ciudad")` | Un grupo dentro de la sección |
| `st.header("Resultados", anchor="resultados")` | Un identificador para enlazar a la sección |
| `st.text("Madrid 2.449 €")` | Texto plano, monoespaciado, sin formato |
| `st.caption("Fuente: datos de Brújula")` | Texto pequeño de apoyo |
| `st.markdown("**Negrita**, *cursiva* y enlace")` | Markdown en una línea |
| `st.markdown("> Una cita")` | Una cita; también sirve para listas y tablas |
| `st.badge("Nuevo", color="green")` | Una etiqueta de color |
| `st.divider()` | Una línea que separa secciones |
| `st.space("medium")` | Aire vertical; también `"small"`, `"large"` o píxeles |

## HTML

| Función | Qué hace |
|---|---|
| `st.html("<b>tarjeta</b>")` | HTML sin ejecutar scripts, con su estilo |
| `st.markdown("<b>aviso</b>", unsafe_allow_html=True)` | HTML dentro de Markdown; abre la puerta a inyección |

## Código y fórmulas

| Función | Qué hace |
|---|---|
| `st.code("x = 1", language="python")` | Un bloque de código; `language` pinta el lenguaje |
| `st.code("x = 1", language="python", line_numbers=True)` | Con el número de línea a la izquierda |
| `st.latex(r"I = u \times p")` | Una fórmula centrada; en Markdown, entre `$$` |

`st.echo` muestra el código y lo ejecuta a la vez, y necesita dos líneas:

```python
with st.echo():
    st.write("se ve y se ejecuta")
```

## Mensajes

| Función | Qué hace |
|---|---|
| `st.success("Todo ha ido bien")` | Confirmación verde |
| `st.info("El cálculo tarda unos segundos")` | Aviso neutro |
| `st.warning("Faltan 12 descuentos")` | Aviso amarillo |
| `st.error("No se ha podido leer ventas.csv")` | Error rojo |
| `st.exception(ValueError("falta la columna importe"))` | El mensaje y la traza completa |
| `st.help(pd.read_csv)` | La documentación del objeto, sin salir de la app |
| `with st.expander("Ver el detalle"): st.write("x")` | Un bloque cerrado que se abre con un clic |

## Tres reglas que ahorran errores

| Regla | Motivo |
|---|---|
| Un `st.title` por página y el resto por niveles | Dos títulos al mismo nivel confunden al lector de pantalla |
| El texto de otra persona no entra en `unsafe_allow_html` | Sin limpiar, ese HTML puede ejecutar cosas |
| Cada mensaje dice qué hacer, no solo que algo falla | Que algo falle no arregla nada; decir qué falta, sí |
