# Módulo 3. Entregar la aplicación

Repartir el cuadro de mando en páginas que comparten filtros, probarlo con
pytest y AppTest y publicarlo sin exponer datos ni claves.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Varias páginas que comparten filtros | [`01-varias-paginas`](01-varias-paginas/) | `app.py`, `datos.py`, `calculos.py` y `paginas/` |
| Probar la aplicación | [`02-probar-app`](02-probar-app/) | El proyecto con sus pruebas y `chuleta.md` |
| Publicar sin exponer datos | [`03-publicar`](03-publicar/) | `Dockerfile` y `.dockerignore` |

Además de las lecciones hay otra carpeta
[`practicas/`](practicas/) con dos prácticas nuevas y sus soluciones en
`practicas/soluciones/`.

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
uv run pytest -q
```

La lección de pruebas incluye el proyecto completo de la lección anterior con
sus pruebas; se ejecuta con `uv run pytest`. La explicación de cada paso está
en la lección del curso.
