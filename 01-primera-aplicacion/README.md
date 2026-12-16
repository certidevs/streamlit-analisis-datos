# Módulo 1. Del cuaderno a la aplicación

La primera aplicación con Streamlit: un desplegable, un indicador y un gráfico;
después indicadores con su comparación, filtros que avisan cuando faltan y una
pantalla ordenada que se lee igual en un móvil.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Tu primera aplicación con Streamlit | [`01-primera-app`](01-primera-app/) | `app.py` |
| Indicadores, tablas y gráficos | [`02-indicadores-tablas`](02-indicadores-tablas/) | `app.py` |
| Filtros que se entienden | [`03-filtros`](03-filtros/) | `app.py` y `chuleta.md` |
| Ordenar la pantalla | [`04-ordenar-pantalla`](04-ordenar-pantalla/) | `app.py` y `.streamlit/config.toml` |

Además de las lecciones hay una carpeta
[`practicas/`](practicas/) con dos prácticas nuevas y sus soluciones en
`practicas/soluciones/`.

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

Cada lección sustituye a la anterior: la app de una lección es la versión
completa de la anterior con lo nuevo añadido. La explicación de cada paso
está en la lección del curso.
