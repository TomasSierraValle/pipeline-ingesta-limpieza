# Pre-entrega: Pipeline de Ingesta y Limpieza

## Objetivo
Pipeline ETL modular: extrae un CSV, limpia y transforma los datos y los almacena en Parquet.

## Estructura
```text
pipeline-ingesta-limpieza/
├── data/ventas_ejemplo.csv
├── output/ventas_limpias.parquet  # se genera al ejecutar
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Instalación
Se requiere Python 3.9 o superior.

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

Instalar dependencias:
```bash
python -m pip install -r requirements.txt
```

## Ejecución
Desde la carpeta raíz:
```bash
python main.py
```
Se genera `output/ventas_limpias.parquet`.

## Etapas
- **Extracción (`src/extract.py`):** lee el CSV con `read_csv`, tipa identificadores como `string`, atributos categóricos como `category` y parsea fechas.
- **Transformación (`src/transform.py`):** normaliza nombres de columnas, elimina duplicados exactos, convierte tipos, elimina filas sin datos esenciales y asigna `SIN_DATO` a regiones faltantes. También descarta cantidades no positivas y precios negativos, y calcula `total_venta`.
- **Carga (`src/load.py`):** exporta Parquet con compresión Snappy.
- **Orquestación (`main.py`):** ejecuta las etapas en orden e informa los registros procesados.

## Decisiones sobre valores nulos
Se eliminan filas sin ID de venta, fecha, producto, cantidad o precio porque no se puede identificar o calcular correctamente la venta. La región es descriptiva y no crítica, por eso se imputa como `SIN_DATO` en lugar de perder una venta válida.

## ¿Por qué Parquet?
Parquet es columnar, conserva tipos de datos y admite compresión. En análisis y Machine Learning permite leer columnas seleccionadas y suele reducir almacenamiento y tiempo de lectura frente a CSV. El modelado igualmente requiere preparar las variables según cada algoritmo.

## Dataset
`data/ventas_ejemplo.csv` contiene datos ficticios pequeños e incluye intencionalmente duplicados y valores nulos para demostrar la limpieza. Para archivos grandes, se recomienda no subir el dataset original: documentar su fuente y excluirlo con `.gitignore`.
