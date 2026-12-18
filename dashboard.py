import subprocess
import os
import logging

# Configurar logs para guardar errores y actividad
logging.basicConfig(filename='data/dashboard.log', level=logging.INFO, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

def ejecutar_script(nombre_script):
    ruta = os.path.join("src", nombre_script)
    if os.path.exists(ruta):
        print(f"\n[INFO] Ejecutando {nombre_script}...")
        logging.info(f"Ejecutando {nombre_script}")
        try:
            subprocess.run(["python", ruta])
        except Exception as e:
            logging.error(f"Error en {nombre_script}: {e}")
    else:
        print(f"\n[ERROR] No se encuentra {ruta}")

def menu():
    print("\n=== DASHBOARD PROFESIONAL ===")
    print("1. Organizador")
    print("2. Gastos")
    print("3. Clima")
    print("4. Monitor Precios")
    print("5. Salir")
    return input("Elige: ")

if __name__ == "__main__":
    logging.info("Dashboard iniciado")
    while True:
        opción = menu()
        if opción == "1": ejecutar_script("organizador.py")
        elif opción == "2": ejecutar_script("gastos.py")
        elif opción == "3": ejecutar_script("clima_scraper.py")
        elif opción == "4": ejecutar_script("monitor_precios.py")
        elif opción == "5": break