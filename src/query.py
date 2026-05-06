import sqlite3
import pandas as pd

def cargar_en_db(df, db_path="data/ventas.db"):
    conn = sqlite3.connect(db_path)
    df.to_sql("ventas", conn, if_exists="replace", index=False)
    print(f" Datos cargados en SQLite: {db_path}")
    return conn

def query(conn, sql):
    return pd.read_sql_query(sql, conn)

def analizar (conn):
    print("\n --- Top 5 productos por revenue total ---")
    df1 = query (conn, """
                 SELECT producto, 
                        SUM(revenue) AS revenue_total,
                        SUM(cantidad) AS unidades_vendidas
                 FROM ventas
                 GROUP BY producto
                 ORDER BY revenue_total DESC
                 LIMIT 5
    """)
    print(df1)

    print("\n --- Revenue mensual ---")
    df2 = query(conn, """
                SELECT mes,
                        COUNT(*) AS num_transacciones,
                        ROUND(SUM(revenue), 2) AS revenue_mes
                FROM ventas
                GROUP BY mes
                ORDER BY mes          
    """)
    print(df2)

    print("\n --- Región con más ingresos ---")
    df3 = query(conn,"""
                SELECT region,
                        ROUND(SUM(revenue), 2) AS revenue_total,
                        ROUND(AVG(revenue), 2) AS ticket_promedio
                FROM ventas
                GROUP BY region
                ORDER BY revenue_total DESC
    """)
    print(df3)

    print("\n --- Revenue por categoría y trimestre ---")
    df4 = query(conn, """
                SELECT categoria,
                        trimestre,
                        ROUND(SUM(revenue), 2) AS revenue_total
                FROM ventas
                GROUP BY categoria, trimestre
                ORDER BY categoria, trimestre
    """)
    print(df4)

    return df1, df2, df3, df4

def cerrar(conn):
    conn.close()
    print(" Conexión a SQLite cerrada.")

def ejecutar(df):
    print("\n[ Módulo 3] Consultas SQL")
    conn =  cargar_en_db(df)
    resultados = analizar(conn)
    cerrar(conn)
    return resultados