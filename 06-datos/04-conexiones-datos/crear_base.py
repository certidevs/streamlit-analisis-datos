from pathlib import Path

import duckdb

AQUI = Path(__file__).resolve().parent
DATOS = AQUI.parents[1] / "datos"  # la carpeta datos del repositorio

# Crea brujula.duckdb junto a este fichero, a partir del CSV de ventas.
# Ejecútalo una vez antes de abrir buscar.py o buscar_mal.py.
con = duckdb.connect(str(AQUI / "brujula.duckdb"))
con.execute(
    f"CREATE OR REPLACE TABLE ventas AS SELECT * FROM read_csv('{DATOS / 'ventas.csv'}')"
)
con.close()
print(f"Base creada en {AQUI / 'brujula.duckdb'}")
