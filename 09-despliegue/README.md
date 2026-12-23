# Módulo 9. Entregar la aplicación

La última parte: varias páginas que comparten filtros, la sesión de quien entra,
las pruebas que evitan romperlo todo, publicar en la nube y empaquetar con
Docker.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Aplicaciones multipágina | [`01-aplicaciones-multipagina`](01-aplicaciones-multipagina/) | `app.py`, `datos.py`, `calculos.py`, `paginas/` y `README.md` |
| Autenticación | [`02-autenticacion`](02-autenticacion/) | `app.py`, `login_simulado.py` y `.streamlit/secrets.example.toml` |
| Análisis y pruebas | [`03-analisis-y-pruebas`](03-analisis-y-pruebas/) | El proyecto con sus pruebas y su `chuleta.md` |
| Despliegue en Community Cloud | [`04-despliegue-community-cloud`](04-despliegue-community-cloud/) | `app.py`, `requirements.txt` y `.streamlit/config.toml` |
| Docker y componentes | [`05-docker-y-componentes`](05-docker-y-componentes/) | `Dockerfile`, `.dockerignore` y `app.py` |

Al final del módulo hay un [`chuleta.md`](chuleta.md) con las órdenes de
despliegue y una carpeta [`practicas/`](practicas/) con dos prácticas nuevas y
sus soluciones en `practicas/soluciones/`. Además hay una carpeta
[`plantillas/`](plantillas/) con piezas listas para llevar a tu proyecto, con
sus pruebas.

Ejecutar una lección, desde la carpeta del repositorio:

```bash
uv run streamlit run 09-despliegue/01-aplicaciones-multipagina/app.py
uv run pytest 09-despliegue/03-analisis-y-pruebas/tests -q
```
