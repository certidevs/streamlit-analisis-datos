# Autenticación

`app.py`: la comprobación de sesión y los botones de entrada. Sin credenciales
en `.streamlit/secrets.toml` muestra el aviso y no puede iniciar sesión.

`login_simulado.py`: el mismo patrón con una sesión simulada, para probar el
flujo completo sin configurar un proveedor.

`.streamlit/secrets.example.toml`: dónde van las credenciales del proveedor.

```bash
uv run streamlit run 09-despliegue/02-autenticacion/login_simulado.py
```

Para el inicio de sesión real hace falta `uv add "streamlit[auth]"` y copiar
`secrets.example.toml` a `secrets.toml` con tus claves. Ese fichero no se sube.
