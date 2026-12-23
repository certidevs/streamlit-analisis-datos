# Módulo 4. Visualización

Los gráficos del módulo, con los datos de Brújula: los gráficos rápidos de
Streamlit, los mapas, Matplotlib y Seaborn, Plotly y Altair. Cada carpeta es
una app que se ejecuta tal cual.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Gráficos nativos | [`01-graficos-nativos`](01-graficos-nativos/) | `app.py` y `panel.py` |
| Mapas | [`02-mapas`](02-mapas/) | `app.py` y `capas.py` |
| Matplotlib y Seaborn | [`03-matplotlib-y-seaborn`](03-matplotlib-y-seaborn/) | `app.py` y `seaborn_tipos.py` |
| Plotly | [`04-plotly`](04-plotly/) | `app.py` y `subplots.py` |
| Altair y Graphviz | [`05-altair-y-graphviz`](05-altair-y-graphviz/) | `app.py` y `grafo.py` |

Al final del módulo hay un [`chuleta.md`](chuleta.md) con la firma de cada
gráfico y una carpeta [`practicas/`](practicas/) con tres prácticas nuevas y
sus soluciones en `practicas/soluciones/`.

Ejecutar una lección, desde la carpeta del repositorio:

```bash
uv run streamlit run 04-visualizacion/01-graficos-nativos/app.py
```

Las coordenadas de la lección de mapas son las del centro de cada ciudad,
aproximadas: sirven para situar los puntos, no para medir distancias.
