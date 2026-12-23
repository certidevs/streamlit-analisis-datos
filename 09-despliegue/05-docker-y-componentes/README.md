# Docker y componentes

`app.py`: la aplicación que se empaqueta.

`Dockerfile` y `.dockerignore`: la imagen y lo que no entra en ella. La imagen
se construye desde la carpeta del repositorio, porque necesita `pyproject.toml`
y `uv.lock`:

```bash
docker build -f 09-despliegue/05-docker-y-componentes/Dockerfile -t panel-brujula .

# Los datos van montados como volumen, no dentro de la imagen
docker run -p 8501:8501 -v "$(pwd)/datos:/app/datos" panel-brujula
```

Los componentes personalizados de la comunidad (`streamlit-option-menu`,
`streamlit-folium` y otros) se añaden con `uv add` y se usan como cualquier
otra biblioteca: la lección los compara y dice cuándo no hacen falta.
