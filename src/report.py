import os
import logging
from datetime import datetime
import pandas as pd

def configurar_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

def generar_reporte(resultados, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(output_dir, f"reporte_{timestamp}.csv")

    df_top_productos, df_mensual, df_regiones, df_categorias = resultados

    with open(filepath, "w", encoding="utf-8") as f:
    
        f.write("TOP 5 PRODUCTOS POR REVENUE\n")
        f.write(df_top_productos.to_csv(index=False))

        f.write("\nREVENUE MENSUAL\n")
        f.write(df_mensual.to_csv(index=False))

        f.write("\nREGIONES\n")
        f.write(df_regiones.to_csv(index=False))

        f.write("\nREVENUE POR CATEGORÍA Y TRIMESTRE\n")
        f.write(df_categorias.to_csv(index=False))

    logging.info(f"Reporte generado: {filepath}")
    return filepath

def ejecutar(resultados):
    logging.info("[ Módulo 4 ] Generando reporte")
    filepath = generar_reporte(resultados)
    return filepath