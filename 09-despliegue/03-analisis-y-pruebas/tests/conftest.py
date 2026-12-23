import sys
from pathlib import Path

# Las pruebas de esta carpeta prueban el proyecto de la lección: su app.py,
# sus datos.py y sus calculos.py. Aquí se pone el proyecto en el camino de
# Python para que los `from calculos import ...` las encuentren.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
