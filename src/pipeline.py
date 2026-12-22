import requests
import pandas as pd
import sqlite3
from pathlib import Path

URL = "https://www.datos.gov.co/resource/9vha-vh9n.json"


def extraer(tamano_pagina=50000):
    paginas = []
    offset = 0

    while True:
        respuesta = requests.get(
            URL,
            params={
                "$where": "departamento = 'ATLÁNTICO'",
                "$order": ":id",
                "$limit": tamano_pagina,
                "$offset": offset,
            },
            timeout=60,
        )
        respuesta.raise_for_status()
        datos = respuesta.json()

        if not datos:
            break

        paginas.append(pd.DataFrame(datos))
        offset += tamano_pagina

    return pd.concat(paginas, ignore_index=True)


def transformar(df):
    df = df[df["departamento"] == "ATLÁNTICO"].copy()
    df["fecha_hecho"] = pd.to_datetime(df["fecha_hecho"], format="%d/%m/%Y")
    df["municipio"] = (
        df["municipio"].str.replace(r"\s*\(CT\)", "", regex=True).str.strip()
    )
    df["cantidad"] = pd.to_numeric(df["cantidad"])
    return df


def cargar(df, ruta="data/hurto_atlantico.db"):
    Path(ruta).parent.mkdir(exist_ok=True)
    with sqlite3.connect(ruta) as conexion:
        df.to_sql("hurtos", conexion, if_exists="replace", index=False)


if __name__ == "__main__":
    df = transformar(extraer())
    cargar(df)
    print(len(df), "filas guardadas")
    print("Total de hurtos:", df["cantidad"].sum())