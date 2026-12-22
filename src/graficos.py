import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

with sqlite3.connect("data/hurto_atlantico.db") as conexion:
    consulta = """
        SELECT strftime('%Y', fecha_hecho) AS anio,
               SUM(cantidad) AS total
        FROM hurtos
        GROUP BY anio
        ORDER BY anio
    """
    por_anio = pd.read_sql(consulta, conexion)

print(por_anio)

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(por_anio["anio"], por_anio["total"])
ax.set_title("Hurto de motos y automotores en el Atlántico, por año")
ax.set_xlabel("Año")
ax.set_ylabel("Cantidad de hurtos")
plt.xticks(rotation=45)
plt.tight_layout()

Path("graficos").mkdir(exist_ok=True)
plt.savefig("graficos/hurtos_por_anio.png", dpi=150)
plt.show()