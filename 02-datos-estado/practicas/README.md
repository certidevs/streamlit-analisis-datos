# Prácticas del módulo 2

Dos prácticas nuevas con los datos de Brújula, distintas de las lecciones y de
los retos evaluables del curso. El enunciado está al principio de cada app y
las comprobaciones, en el propio enunciado: fallan hasta que los TODO están
resueltos.

| Práctica | Qué se practica | Ejecutar |
|---|---|---|
| `practica_1/` | Una lista que sobrevive a los cambios con session_state | `uv run streamlit run 02-datos-estado/practicas/practica_1/app.py` |
| `practica_2/` | La caché de una función con `@st.cache_data` | `uv run streamlit run 02-datos-estado/practicas/practica_2/app.py` |

Las soluciones están en `soluciones/`, y las prueban AppTest en
`tests/test_practicas.py` de la raíz del repositorio.
