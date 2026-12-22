import sqlite3

import pandas as pd

RUTA_DB = "data/hurto_atlantico.db"
ANIO = 2025

CRUCE = """
    substr(h.codigo_dane, 1, 5) = p.codigo_municipio
    AND CAST(strftime('%Y', h.fecha_hecho) AS INTEGER) = p.anio
"""

with sqlite3.connect(RUTA_DB) as conexion:
    # Revisión: hurtos (2010-2025) que no encontraron su población
    revision = pd.read_sql(
        f"""
        SELECT COALESCE(SUM(h.cantidad), 0) AS hurtos_sin_poblacion
        FROM hurtos h
        LEFT JOIN poblacion p ON {CRUCE}
        WHERE strftime('%Y', h.fecha_hecho) < '2026'
          AND p.poblacion IS NULL
        """,
        conexion,
    )
    print(revision)

    # Tasa por municipio en un año
    consulta = f"""
        WITH hurtos_anio AS (
            SELECT substr(codigo_dane, 1, 5) AS codigo_municipio,
                   CAST(strftime('%Y', fecha_hecho) AS INTEGER) AS anio,
                   SUM(cantidad) AS hurtos
            FROM hurtos
            GROUP BY codigo_municipio, anio
        )
        SELECT p.municipio,
               COALESCE(h.hurtos, 0) AS hurtos,
               p.poblacion,
               ROUND(COALESCE(h.hurtos, 0) * 100000.0 / p.poblacion, 1) AS tasa_100k
        FROM poblacion p
        LEFT JOIN hurtos_anio h
          ON h.codigo_municipio = p.codigo_municipio
         AND h.anio = p.anio
        WHERE p.anio = {ANIO}
        ORDER BY tasa_100k DESC
    """
    print(pd.read_sql(consulta, conexion).to_string())