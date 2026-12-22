import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

with sqlite3.connect("data/hurto_atlantico.db") as conexion:
    consulta = """
        SELECT strftime('%m', fecha_hecho) AS mes,
               SUM(cantidad) AS total
        FROM hurtos
        WHERE strftime('%Y', fecha_hecho) < '2026'
        GROUP BY mes
        ORDER BY mes
    """
    por_mes = pd.read_sql(consulta, conexion)

print(por_mes)

nombres = ["Ene", "Feb", "Mar", "Abr", "May", "Jun",
           "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(nombres, por_mes["total"])
ax.set_title("Hurtos por mes en el Atlántico (2010-2025, acumulado)")
ax.set_xlabel("Mes")
ax.set_ylabel("Cantidad de hurtos")
plt.tight_layout()

Path("graficos").mkdir(exist_ok=True)
plt.savefig("graficos/hurtos_por_mes.png", dpi=150)
plt.show()