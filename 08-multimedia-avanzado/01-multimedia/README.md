# Multimedia

`app.py`: una imagen y un audio, los dos generados en la propia app, para que se
ejecute sin ficheros sueltos.

`galeria.py`: la misma imagen en varias columnas, con su pie y su descarga.

```bash
uv run streamlit run 08-multimedia-avanzado/01-multimedia/app.py
```

Para enseñar un vídeo o un PDF con `st.video` y `st.pdf` hace falta un fichero
tuyo: Streamlit no baja nada por su cuenta.
