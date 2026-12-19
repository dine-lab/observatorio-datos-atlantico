import requests
import pandas as pd

url = "https://www.datos.gov.co/resource/9vha-vh9n.json"
respuesta = requests.get(url, params={"$limit": 5000})
datos = respuesta.json()

df = pd.DataFrame(datos)
atlantico = df[df["departamento"] == "ATLÁNTICO"]

print(len(atlantico))
print(atlantico["municipio"].unique())
print(atlantico["fecha_hecho"].head())

atlantico = atlantico.copy()
atlantico["fecha_hecho"] = pd.to_datetime(atlantico["fecha_hecho"], format="%d/%m/%Y")

print(atlantico["fecha_hecho"].dtype)
print(atlantico["fecha_hecho"].min())
print(atlantico["fecha_hecho"].max())

atlantico["municipio"] = (
    atlantico["municipio"]
    .str.replace(r"\s*\(CT\)", "", regex=True)
    .str.strip()
)

print(atlantico["municipio"].unique())