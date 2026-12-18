import json
import time
import random
from datetime import datetime

# Archivo donde guardaremos el historial de precios
DB_FILE = "historial_precios.json"

def simular_obtener_precio_web(url):
    """
    Simula el scraping de una web. 
    En el futuro, aquí usarás BeautifulSoup o Selenium.
    """
    # Simulamos una fluctuación de precio entre $15,000 y $20,000
    return round(random.uniform(15000, 20000), 2)

def cargar_historial():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def guardar_historial(historial):
    with open(DB_FILE, "w") as f:
        json.dump(historial, f, indent=4)

def monitorear():
    productos = {
        "iPhone 15": "https://tienda.com/iphone15",
        "Laptop Gamer": "https://tienda.com/laptop",
        "Audífonos Pro": "https://tienda.com/audifonos"
    }
    
    umbral_alerta = 17000.00 # Queremos saber si baja de 17k
    historial = cargar_historial()
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"\n--- INICIANDO MONITOREO ({ahora}) ---")
    print(f"Buscando ofertas por debajo de: ${umbral_alerta:,.2f}\n")

    for nombre, url in productos.items():
        precio_actual = simular_obtener_precio_web(url)
        precio_anterior = historial.get(nombre, {}).get("ultimo_precio", 0)
        
        print(f"Checking {nombre}...")
        print(f"  Precio actual: ${precio_actual:,.2f}")

        # Lógica de Alerta
        if precio_actual < umbral_alerta:
            print(f"  🔥 ¡OFERTA DETECTADA! {nombre} está en ${precio_actual:,.2f}")
        
        # Lógica de Cambio de Precio
        if precio_anterior != 0 and precio_actual < precio_anterior:
            ahorro = precio_anterior - precio_actual
            print(f"  📉 ¡Bajo de precio! Ahorraste ${ahorro:,.2f} respecto a la última vez.")
        
        # Actualizar historial
        historial[nombre] = {
            "ultimo_precio": precio_actual,
            "ultima_consulta": ahora
        }

    guardar_historial(historial)
    print("\n--- MONITOREO FINALIZADO. Datos guardados en JSON. ---")

if __name__ == "__main__":
    # Simulamos que corre 3 veces para ver fluctuaciones
    for i in range(3):
        monitorear()
        if i < 2:
            print("\nEsperando 3 segundos para la siguiente consulta...")
            time.sleep(3)