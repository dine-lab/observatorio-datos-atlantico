import requests
import pandas as pd

URL = "https://www.datos.gov.co/resource/9vha-vh9n.json"


def extraer(limite=5000):
    respuesta = requests.get(URL, params={"$limit": limite})
    respuesta.raise_for_status()
    return pd.DataFrame(respuesta.json())


def transformar(df):
    df = df[df["departamento"] == "ATLÁNTICO"].copy()
    df["fecha_hecho"] = pd.to_datetime(df["fecha_hecho"], format="%d/%m/%Y")
    df["municipio"] = (
        df["municipio"].str.replace(r"\s*\(CT\)", "", regex=True).str.strip()
    )
    df["cantidad"] = pd.to_numeric(df["cantidad"])
    return df


if __name__ == "__main__":
    df = transformar(extraer())
    print(df.head())
    print(len(df), "filas del Atlántico")