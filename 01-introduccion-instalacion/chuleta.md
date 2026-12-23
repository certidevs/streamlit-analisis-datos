# Chuleta: los primeros pasos

Las funciones del módulo 1 en una tabla. Las filas usan `df`, un DataFrame de
pandas, y `s`, una Serie numérica. La explicación de cada una está en las
lecciones del curso.

## Escribir texto

| Función | Qué hace |
|---|---|
| `st.set_page_config(page_title="Panel", layout="wide")` | Título de la pestaña y ancho; va la primera línea del script |
| `st.title("Ventas de la semana")` | El título grande, uno por página |
| `st.header("Resumen")` | El inicio de una sección |
| `st.subheader("Por ciudad")` | Un grupo dentro de la sección |
| `st.text("Linea 1")` | Texto plano con tipografía monoespaciada |
| `st.caption("Fuente: ventas de la semana")` | Texto pequeño de apoyo |
| `st.write(df)` | Escribe casi cualquier cosa y decide solo cómo pintarlo |
| `st.write("**Negrita** y `codigo`")` | Markdown en una línea |
| `st.code("import streamlit as st")` | Código mostrado; `language="python"` pinta el lenguaje |

## Mostrar datos

| Función | Qué hace |
|---|---|
| `st.dataframe(df, hide_index=True)` | Una tabla ordenable y con columnas anchas |
| `st.dataframe(df, height="content")` | La tabla sin su barra de desplazamiento propia |
| `st.metric("Ventas", "468.401 €")` | Un indicador; `delta="3 %"` añade la comparación |
| `st.bar_chart(s)` | Barras de una Serie o de un DataFrame |
| `st.line_chart(datos, x="fecha", y="importe")` | Una línea por columna numérica |
| `st.divider()` | Una línea que separa bloques |

## Ejecutar y configurar

| Función u opción | Qué hace |
|---|---|
| `streamlit run app.py` | Arranca la app y abre el navegador |
| `streamlit run app.py --server.port 8502` | Usa otro puerto si el 8501 está ocupado |
| `streamlit run app.py --server.headless true` | No abre el navegador; para un servidor |
| `st.set_option("client.showErrorDetails", True)` | Cambia una opción en tiempo de ejecución |
| `st.secrets["api_key"]` | Lee un valor de `.streamlit/secrets.toml` |
| `"api_key" in st.secrets` | Comprueba si el secreto existe antes de leerlo |

## Tres reglas que ahorran errores

| Regla | Motivo |
|---|---|
| `st.set_page_config` es la primera llamada del script | Streamlit avisa y no la aplica si va después de escribir |
| Las credenciales van en secretos o en variables de entorno | Un fichero con claves subido a GitHub se copia en minutos |
| Todo el script se ejecuta en cada interacción | Lo que cuelga de un control se recalcula solo; lo caro, con caché |
