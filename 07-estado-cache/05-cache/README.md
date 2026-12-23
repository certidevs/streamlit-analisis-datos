# Caché

`app.py`: lo mismo con y sin `@st.cache_data`, con el reloj delante. La primera
lectura tarda tres segundos; las siguientes, no.

`recursos.py`: `@st.cache_resource` para lo que no se copia, como una conexión.

`limpiar.py`: borrar la caché a mano cuando los datos cambian.

```bash
uv run streamlit run 07-estado-cache/05-cache/app.py
```
