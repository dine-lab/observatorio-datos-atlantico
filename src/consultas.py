import sqlite3
import pandas as pd

with sqlite3.connect("data/hurto_atlantico.db") as conexion:
    consulta = """
        SELECT municipio, SUM(cantidad) AS total
        FROM hurtos
        GROUP BY municipio
        ORDER BY total DESC
    """
    print(pd.read_sql(consulta, conexion))