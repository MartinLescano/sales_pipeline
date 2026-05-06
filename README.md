# Sales Pipeline

Pipeline de análisis de ventas construido con Python, Pandas, NumPy y SQL.  
Proyecto de práctica — Etapa 1 del camino hacia Data Engineering.

## ¿Qué hace?

Genera un dataset simulado de ventas, lo limpia y transforma, lo consulta con SQL y exporta un reporte automatizado. Todo orquestado desde un único script ejecutable con parámetros.

## Tecnologías

- Python 3.x
- Pandas / NumPy
- SQLite (via sqlite3)
- argparse / logging

## Estructura

sales_pipeline/
├── src/
│   ├── generate_data.py   # Módulo 1: genera el CSV simulado
│   ├── transform.py       # Módulo 2: limpieza y transformación con Pandas
│   ├── query.py           # Módulo 3: consultas SQL con SQLite
│   └── report.py          # Módulo 4: genera el reporte final
├── main.py                # Orquesta el pipeline completo
├── requirements.txt       # Dependencias
└── .gitignore

## Instalación

```bash
git clone https://github.com/MartinLescano/sales_pipeline.git
cd sales_pipeline
pip install -r requirements.txt
```

## Uso

```bash
# Correr el pipeline completo
python main.py

# Generar más filas
python main.py --filas 5000

# Usar el CSV existente sin regenerar datos
python main.py --skip-generate
```

## Output

El pipeline genera:
- `data/raw/ventas_2025.csv` — datos simulados crudos
- `data/processed/ventas_limpias.csv` — datos limpios y transformados
- `output/reporte_YYYYMMDD_HHMMSS.csv` — reporte con KPIs de ventas