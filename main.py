import os
import argparse
import logging
from src.generate_data import generar_dataset
from src.transform import ejecutar as transformar
from src.query import ejecutar as consultar
from src.report import ejecutar as reportar, configurar_logging

RAW_DATA_PATH = "data/raw/ventas_2025.csv"
PROCESSED_DATA_PATH = "data/processed/ventas_limpias.csv"
NUM_FILAS = 1200

def parse_args():
    parser = argparse.ArgumentParser(description="Pipeline de análisis de ventas")
    parser.add_argument("--filas", type=int, default=NUM_FILAS, help="Cantidad de filas a generar")
    parser.add_argument("--skip-generate", action="store_true", help="Omite la generación de datos y usa el CSV existente")
    return parser.parse_args()

def main():
    configurar_logging()
    args = parse_args()
    
    os.makedirs("data/raw", exist_ok=True)

    if not args.skip_generate:
        logging.info("[ Módulo 1 ] Generando datos...")
        generar_dataset(RAW_DATA_PATH, num_filas=args.filas)
    else:
        logging.info("[ Módulo 1 ] Omitido - usando CSV existente")

    """ print("[ Módulo 1 ] Generando datos...")
    generar_dataset(RAW_DATA_PATH, num_filas=NUM_FILAS) """

    df_limpio = transformar(RAW_DATA_PATH, PROCESSED_DATA_PATH)

    resultados = consultar(df_limpio)

    reportar(resultados)

    logging.info("Pipeline finalizado.")

if __name__ == "__main__":
    main()