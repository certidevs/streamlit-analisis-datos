# Publicar sin exponer datos

`Dockerfile` y `.dockerignore`: la plantilla para llevar la aplicación a un
servidor de la empresa, con los datos y los secretos fuera de la imagen.

```bash
docker build -t brujula .
docker run --rm --name brujula -p 8501:8501 -v "$(pwd)/datos:/app/datos:ro" brujula
```

Las claves van en `.streamlit/secrets.toml`, que nunca entra en Git ni en la
imagen. La explicación de las tres vías de publicación está en la lección del
curso.
