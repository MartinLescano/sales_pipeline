import csv
import random
from datetime import date, timedelta

PRODUCTOS = ["Laptop", "Monitor", "Teclado", "Mouse", "Auriculares", "Webcam"]
REGIONES = ["Norte", "Sur", "Este", "Oeste", "Centro"]
CATEGORIAS = {
    "Laptop": "Computación",
    "Monitor": "Computación",
    "Teclado": "Periféricos",
    "Mouse": "Periféricos",
    "Auriculares": "Audio",
    "Webcam": "Audio",}
PRECIOS_BASE = {
    "Laptop": 850,
    "Monitor": 320,
    "Teclado": 45,
    "Mouse": 25,
    "Auriculares": 75,
    "Webcam": 90,
}

def generar_venta(fecha):
    producto = random.choice(PRODUCTOS)
    cantidad = random.randint(1, 20)
    variacion = random.uniform(0.85, 1.15)
    precio = round(PRECIOS_BASE[producto] * variacion, 2)
    return {
        "fecha": fecha,
        "producto": producto,
        "categoria": CATEGORIAS[producto],
        "region": random.choice(REGIONES),
        "cantidad": cantidad,
        "precio_unitario": precio,
        "revenue": round(cantidad * precio, 2),
    }

def generar_dataset(nombre_archivo, num_filas=1000):
    fecha_inicio = date(2025, 1, 1)
    fecha_fin = date(2025, 12, 31)
    rango_dias = (fecha_fin - fecha_inicio).days

    campos = ["fecha", "producto", "categoria", "region", "cantidad", "precio_unitario", "revenue"]

    with open(nombre_archivo,'w', newline='', encoding='utf-8') as archivo:
        writer = csv.DictWriter(archivo, fieldnames=campos)
        writer.writeheader()
        for _ in range(num_filas):
            dias_aleatorios = random.randint(0, rango_dias)
            fecha = fecha_inicio + timedelta(days=dias_aleatorios)
            venta = generar_venta(fecha)
            writer.writerow(venta)
    
    print(f"Archivo '{nombre_archivo}' generado con {num_filas} filas.")

if __name__ == "__main__":
    generar_dataset("ventas_2025.csv", num_filas=1200)