import pandas as pd
import numpy as np

def cargar_datos(filepath):
    df = pd.read_csv(filepath, parse_dates=["fecha"])
    print(f"  Filas cargadas: {len(df)}")
    print(f"  Columnas: {list(df.columns)}")
    return df

def inspeccionar(df):
    print(f"\n Tipos de datos:\n{df.dtypes}")
    print(f"\n Valores nulos por columna:\n{df.isnull().sum()}")
    print(f"\n Primeras 3 filas:\n{df.head(3)}")

def limpiar(df):
    filas_antes = len(df)
    df = df.drop_duplicates()
    filas_despues =len(df)
    print(f" Duplicados eliminados: {filas_antes - filas_despues}")

    df = df.dropna()
    print(f" Filas tras eliminar nulos: {len(df)}")

    df["producto"] = df["producto"].str.strip().str.title()
    df["region"] = df["region"].str.strip().str.title()
    df["categoria"] = df["categoria"].str.strip().str.title()

    return df

def transformar(df):
    df["mes"] = df["fecha"].dt.month
    df["trimestre"] = df["fecha"].dt.quarter
    df["anio"] = df["fecha"].dt.year

    df["revenue_recalculado"] = np.round(df["cantidad"] * df["precio_unitario"], 2)

    return df

def guardar(df, filepath):
    import os
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f" Datos limpios guardados en : {filepath}")

def ejecutar(input_path, output_path):
    print("\n[ Módulo 2 ] Limpieza y transformación")
    df = cargar_datos(input_path)
    inspeccionar(df)
    df = limpiar(df)
    df = transformar(df)
    guardar(df, output_path)
    return df