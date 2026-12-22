# Observatorio de datos abiertos del Atlántico

Pipeline en Python que descarga, limpia y analiza los registros de **hurto de motocicletas y automotores en el Atlántico** (Colombia), a partir de datos abiertos de la Policía Nacional.

## ¿Qué hace?

1. **Extrae** los datos desde la API de datos.gov.co, paginando la descarga.
2. **Transforma**: convierte fechas, limpia nombres de municipios y ajusta tipos de datos.
3. **Carga** el resultado en una base de datos SQLite.
4. **Analiza y grafica** con consultas SQL y matplotlib.

## Resultados

![Hurtos por año](graficos/hurtos_por_anio.png)

- Los registros muestran un aumento marcado en 2021 y un máximo en 2023, con descenso en 2024 y 2025.
- Barranquilla y Soledad concentran cerca del 84 % de los registros.
- No se observa una estacionalidad clara por mes.

![Hurtos por mes](graficos/hurtos_por_mes.png)

> Los datos son de hechos **denunciados**. Los cambios pueden reflejar variaciones en la denuncia o en la metodología de registro, no solo en la ocurrencia de los hechos. 2026 está incompleto (datos hasta octubre).

## Cómo usarlo

```bash
git clone https://github.com/TU_USUARIO/observatorio-datos-atlantico.git
cd observatorio-datos-atlantico
python -m venv .venv
.venv\Scripts\Activate.ps1      # Windows (en Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt

python src/pipeline.py          # descarga, limpia y guarda en data/
python src/consultas.py         # ranking por municipio
python src/graficos.py          # gráfica por año
python src/graficos_mensual.py  # gráfica por mes
```

## Estructura

```
src/pipeline.py          ETL: extraer, transformar, cargar
src/consultas.py         consultas SQL de ejemplo
src/graficos.py          gráfica anual
src/graficos_mensual.py  gráfica mensual
graficos/                imágenes generadas
data/                    base SQLite (se genera al correr el pipeline)
```

## Fuente de los datos

[Reporte Hurto por Modalidades Policía Nacional](https://www.datos.gov.co/Seguridad-y-Defensa/Reporte-Hurto-por-Modalidades-Polic-a-Nacional/9vha-vh9n), DIJIN - Policía Nacional de Colombia, publicado en el Portal Nacional de Datos Abiertos. Licencia Creative Commons Attribution Share-Alike 4.0. Cifras sujetas a variación.

## Próximos pasos

- Tasas por cada 100.000 habitantes con datos de población del DANE.
- Dashboard interactivo.
- API para consultar los datos.

## Licencia

Código bajo licencia MIT.