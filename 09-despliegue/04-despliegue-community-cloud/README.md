# Despliegue en Community Cloud

`app.py`: la aplicación mínima que se publica, con los secretos leídos del
panel y sin nada de esta máquina.

`requirements.txt`: las bibliotecas, por si el despliegue no lee `pyproject.toml`.

`.streamlit/config.toml`: la configuración del servidor para un equipo o una
nube, sin navegador.

```bash
# Probarla en la red local antes de subirla
uv run streamlit run 09-despliegue/04-despliegue-community-cloud/app.py \
  --server.address 0.0.0.0 --server.headless true
```

Los pasos para subirla (repositorio en GitHub, panel de Community Cloud y sus
secretos) están en la lección del curso: no dependen de este repositorio.
