# Observatorio de datos abiertos del Atlántico

Pipeline en Python que descarga, limpia y analiza los registros de **hurto de motocicletas y automotores en el Atlántico** (Colombia), a partir de datos abiertos de la Policía Nacional, y calcula tasas por cada 100.000 habitantes con las proyecciones de población del DANE.

## ¿Qué hace?

1. **Extrae** los datos desde la API de datos.gov.co, paginando la descarga.
2. **Transforma**: convierte fechas, limpia nombres de municipios y ajusta tipos de datos.
3. **Carga** el resultado en una base de datos SQLite.
4. **Une** los hurtos con la población municipal del DANE para calcular tasas.
5. **Analiza y grafica** con consultas SQL y matplotlib.

## Resultados

### Hurtos por año

![Hurtos por año](graficos/hurtos_por_anio.png)

- Los registros muestran un aumento marcado en 2021 y un máximo en 2023, con descenso en 2024 y 2025.
- Barranquilla y Soledad concentran cerca del 84 % de los registros.

### Hurtos por mes

![Hurtos por mes](graficos/hurtos_por_mes.png)

- No se observa una estacionalidad clara por mes.

### Tasa por cada 100.000 habitantes

![Tasa por municipio](graficos/tasas_municipios.png)

- La tasa permite comparar municipios de distinto tamaño. En 2025, Barranquilla (119,8), Galapa (97,6), Soledad (70,3) y Malambo (64,8) tienen las tasas más altas.
- En los cuatro municipios de la gráfica, las tasas suben después de 2020 y alcanzan su máximo entre 2021 y 2023.
- Galapa tiene la serie más variable: su población es pequeña y pocos casos mueven mucho la tasa.

> **Cómo leer estos datos.** Son hechos **denunciados**: los cambios pueden reflejar variaciones en la denuncia o en la metodología de registro, no solo en la ocurrencia de los hechos. La tasa mide hurtos por habitante, no por vehículo. En municipios pequeños las tasas son poco estables, porque un caso más o menos las cambia mucho. 2026 está incompleto (datos hasta octubre), por eso las tasas llegan a 2025.

## Cómo usarlo

```bash
git clone https://github.com/dine-lab/observatorio-datos-atlantico.git
cd observatorio-datos-atlantico
python -m venv .venv
.venv\Scripts\Activate.ps1      # Windows (en Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt

python src/pipeline.py          # descarga, limpia y guarda los hurtos en data/
python src/poblacion.py         # carga la población municipal del DANE
python src/tasas.py             # tasas por 100.000 habitantes
python src/consultas.py         # ranking por municipio
python src/graficos.py          # gráfica por año
python src/graficos_mensual.py  # gráfica por mes
python src/graficos_tasas.py    # gráfica de tasas
```

## Estructura

```
src/pipeline.py          ETL: extraer, transformar, cargar
src/poblacion.py         lee y carga la población municipal del DANE
src/tasas.py             tasas por 100.000 habitantes
src/consultas.py         consultas SQL de ejemplo
src/graficos*.py         gráficas
datos_externos/          archivos de población del DANE (Excel)
graficos/                imágenes generadas
data/                    base SQLite (se genera al correr el pipeline)
```

## Fuentes de los datos

- **Hurtos:** [Reporte Hurto por Modalidades Policía Nacional](https://www.datos.gov.co/Seguridad-y-Defensa/Reporte-Hurto-por-Modalidades-Polic-a-Nacional/9vha-vh9n), DIJIN - Policía Nacional de Colombia, publicado en el Portal Nacional de Datos Abiertos. Licencia Creative Commons Attribution Share-Alike 4.0. Cifras sujetas a variación.
- **Población:** [Proyecciones de población municipal](https://www.dane.gov.co/estadisticas-por-tema/demografia-y-poblacion/proyecciones-de-poblacion), DANE, con base en el Censo Nacional de Población y Vivienda 2018 (series 2005-2017 y 2018-2042).

## Próximos pasos

- Dashboard interactivo.
- API para consultar los datos.

## Licencia

Código bajo licencia MIT.