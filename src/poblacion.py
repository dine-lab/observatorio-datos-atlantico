import sqlite3
from pathlib import Path

import pandas as pd

CARPETA = Path("datos_externos")
RUTA_DB = "data/hurto_atlantico.db"


def leer_hoja(archivo, hoja, col_poblacion):
    bruto = pd.read_excel(archivo, sheet_name=hoja, header=None, dtype=str)

    fila_encabezado = bruto.index[bruto[0] == "DP"][0]
    df = bruto.iloc[fila_encabezado + 1:].copy()
    df.columns = bruto.iloc[fila_encabezado].str.strip()

    df = df.dropna(subset=["MPIO"])
    df = df[df["ÁREA GEOGRÁFICA"] == "Total"]

    df["codigo_municipio"] = df["MPIO"].str.zfill(5)
    df = df[df["codigo_municipio"].str.startswith("08")]

    return pd.DataFrame({
        "codigo_municipio": df["codigo_municipio"],
        "municipio": df["DPMP"].str.strip(),
        "anio": pd.to_numeric(df["AÑO"]).astype(int),
        "poblacion": pd.to_numeric(df[col_poblacion]),
    })


def cargar_poblacion():
    antigua = leer_hoja(
        CARPETA / "DCD-area-proypoblacion-Mun-2005-2017_VP.xlsx",
        "NuevaMpal",
        "Población",
    )
    nueva = leer_hoja(
        CARPETA / "PPED-AreaMun-2018-2042_VP.xlsx",
        "PobMunicipalxÁrea",
        "TOTAL",
    )
    return pd.concat([antigua, nueva], ignore_index=True)


if __name__ == "__main__":
    poblacion = cargar_poblacion()

    with sqlite3.connect(RUTA_DB) as conexion:
        poblacion.to_sql("poblacion", conexion, if_exists="replace", index=False)

    print(len(poblacion), "filas")
    print(poblacion["codigo_municipio"].nunique(), "municipios")
    print(poblacion["anio"].min(), "a", poblacion["anio"].max())
    barranquilla = poblacion[
        (poblacion["codigo_municipio"] == "08001")
        & (poblacion["anio"].isin([2010, 2018, 2025]))
    ]
    print(barranquilla)