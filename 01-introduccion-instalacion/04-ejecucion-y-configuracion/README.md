# Ejecutar y configurar

`app.py`: comprueba si hay secretos y recuerda las opciones con las que se
puede arrancar Streamlit.

`opciones.py`: cambia opciones en tiempo de ejecución con `st.set_option`.

`secretos.py`: lee credenciales de `.streamlit/secrets.toml`. Necesita ese
fichero: copia `.streamlit/secrets.example.toml` a `.streamlit/secrets.toml`.

`entorno.py`: la misma idea con variables de entorno.

`.streamlit/config.toml`: la configuración de esta carpeta, con sus cuatro
secciones.

```bash
uv run streamlit run 01-introduccion-instalacion/04-ejecucion-y-configuracion/app.py

# Con otras opciones, sin abrir el navegador
uv run streamlit run 01-introduccion-instalacion/04-ejecucion-y-configuracion/app.py \
  --server.port 8502 --server.headless true
```
