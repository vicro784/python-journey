import json
import time
import random
from datetime import datetime

# Archivo donde guardaremos el historial de precios
DB_FILE = "historial_precios.json"

def simular_obtener_precio_web(url):
    """
    Simula el scraping de una web. 
    En el futuro, aquÃ­ usarÃ¡s BeautifulSoup o Selenium.
    """
    # Simulamos una fluctuaciÃ³n de precio entre $15,000 y $20,000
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
        "iPhone 15": {"url": "https://tienda.com/iphone15", "objetivo": 17000},
        "Laptop Gamer": {"url": "https://tienda.com/laptop", "objetivo": 18000},
        "Audifonos Pro": {"url": "https://tienda.com/audifonos", "objetivo": 2000}
    }
    

    historial = cargar_historial()
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"\n--- INICIANDO MONITOREO ({ahora}) ---")
    
    for nombre, datos in productos.items():
        url = datos["url"]
        umbral_alerta = datos["objetivo"]
        precio_actual = simular_obtener_precio_web(url)
        precio_anterior = historial.get(nombre, {}).get("ultimo_precio", 0)
        
        print(f"Checking {nombre}...")
        print(f"  Precio actual: ${precio_actual:,.2f}")

        # LÃ³gica de Alerta
        if precio_actual < umbral_alerta:
            print(f"  ðŸ”¥ Â¡OFERTA DETECTADA! {nombre} estÃ¡ en ${precio_actual:,.2f}")
        
        # LÃ³gica de Cambio de Precio
        if precio_anterior != 0 and precio_actual < precio_anterior:
            ahorro = precio_anterior - precio_actual
            print(f"  ðŸ“‰ Â¡Bajo de precio! Ahorraste ${ahorro:,.2f} respecto a la Ãºltima vez.")
        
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
