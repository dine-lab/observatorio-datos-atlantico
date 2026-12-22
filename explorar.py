import requests
import pandas as pd

URL = "https://www.datos.gov.co/resource/9vha-vh9n.json"

respuesta = requests.get(
    URL,
    params={
        "$select": "departamento, count(*) as filas",
        "$group": "departamento",
        "$order": "filas DESC",
    },
    timeout=60,
)
print(pd.DataFrame(respuesta.json()).to_string())