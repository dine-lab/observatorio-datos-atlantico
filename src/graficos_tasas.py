import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RUTA_DB = "data/hurto_atlantico.db"
MUNICIPIOS = ["Barranquilla", "Soledad", "Malambo", "Galapa"]

consulta = """
    WITH hurtos_anio AS (
        SELECT substr(codigo_dane, 1, 5) AS codigo_municipio,
               CAST(strftime('%Y', fecha_hecho) AS INTEGER) AS anio,
               SUM(cantidad) AS hurtos
        FROM hurtos
        GROUP BY codigo_municipio, anio
    )
    SELECT p.municipio,
           p.anio,
           COALESCE(h.hurtos, 0) AS hurtos,
           ROUND(COALESCE(h.hurtos, 0) * 100000.0 / p.poblacion, 1) AS tasa_100k
    FROM poblacion p
    LEFT JOIN hurtos_anio h
      ON h.codigo_municipio = p.codigo_municipio
     AND h.anio = p.anio
    WHERE p.anio BETWEEN 2010 AND 2025
"""

with sqlite3.connect(RUTA_DB) as conexion:
    tasas = pd.read_sql(consulta, conexion)

fig, ax = plt.subplots(figsize=(10, 5))
for municipio in MUNICIPIOS:
    datos = tasas[tasas["municipio"] == municipio]
    ax.plot(datos["anio"], datos["tasa_100k"], marker="o", label=municipio)

ax.set_title("Tasa de hurto de motos y automotores por cada 100.000 habitantes")
ax.set_xlabel("Año")
ax.set_ylabel("Hurtos por 100.000 habitantes")
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()

Path("graficos").mkdir(exist_ok=True)
plt.savefig("graficos/tasas_municipios.png", dpi=150)
plt.show()