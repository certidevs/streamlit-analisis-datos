# Módulo 2. Una aplicación rápida que recuerda

Qué se ejecuta en cada cambio y qué se guarda: la caché de funciones, el
estado de sesión, los formularios, la selección en gráficos y la consulta a una
base de datos con parámetros.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Qué se ejecuta y qué se guarda | [`01-ejecucion-cache`](01-ejecucion-cache/) | `app.py` |
| Recordar lo que hace el usuario | [`02-estado-sesion`](02-estado-sesion/) | `app.py` y `sin_estado.py` |
| Formularios y selección en gráficos | [`03-formularios-seleccion`](03-formularios-seleccion/) | `formulario.py` y `grafico.py` |
| Consultar una base de datos | [`04-base-datos`](04-base-datos/) | `crear_base.py`, `buscar.py` y `buscar_mal.py` |

Además de las lecciones hay otra carpeta
[`practicas/`](practicas/) con dos prácticas nuevas y sus soluciones en
`practicas/soluciones/`.

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

La lección de la base de datos necesita un paso extra: crear la base una vez
con `uv run python 02-datos-estado/04-base-datos/crear_base.py`. La explicación
de cada paso está en la lección del curso.
