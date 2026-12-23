# Módulo 1. Introducción e instalación

Qué es Streamlit, cómo se instala con uv y cómo se escribe la primera
aplicación: un script que se ejecuta entero de arriba abajo y se vuelve a
ejecutar en cada interacción.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Qué es Streamlit | [`01-que-es-streamlit`](01-que-es-streamlit/) | `app.py` y `modelo_ejecucion.py` |
| Instalar el entorno | [`02-instalar-el-entorno`](02-instalar-el-entorno/) | `app.py` |
| Tu primera aplicación | [`03-tu-primera-aplicacion`](03-tu-primera-aplicacion/) | `app.py` |
| Ejecutar y configurar | [`04-ejecucion-y-configuracion`](04-ejecucion-y-configuracion/) | `app.py`, `opciones.py`, `secretos.py`, `entorno.py` y `.streamlit/` |

Al final del módulo hay un [`chuleta.md`](chuleta.md) con las funciones del
módulo y una carpeta [`practicas/`](practicas/) con dos prácticas nuevas y sus
soluciones en `practicas/soluciones/`.

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

Cada lección sustituye a la anterior: la app de una lección es la versión
completa de la anterior con lo nuevo añadido. La explicación de cada paso está
en la lección del curso.
