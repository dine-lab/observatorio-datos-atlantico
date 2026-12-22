from pathlib import Path

import pandas as pd

carpeta = Path("datos_externos")

consultas = [
    (carpeta / "DCD-area-proypoblacion-Mun-2005-2017_VP.xlsx", "NuevaMpal", 22),
    (carpeta / "PPED-AreaMun-2018-2042_VP.xlsx", "PobMunicipalxÁrea", 20),
]

for archivo, hoja, filas in consultas:
    print("\n##########", archivo.name, "| hoja:", hoja)
    df = pd.read_excel(archivo, sheet_name=hoja, header=None, nrows=filas)
    print(df.to_string())