# Piezas listas para llevar

Dos módulos sin Streamlit dentro, para copiar a tu proyecto y probarlos allí:

- `informe.py`: el resumen por canal y su texto, con los importes en el formato
  de España.
- `cliente.py`: una llamada con reintentos y registro, para lo que se conecta a
  fuera (una base, una API, un modelo).

```bash
uv run pytest 09-despliegue/plantillas/tests -q
```

No dependen de los datos del repositorio ni de la red: las pruebas de
`tests/` usan casos hechos a mano.
