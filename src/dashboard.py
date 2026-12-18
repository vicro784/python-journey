import subprocess
import os

def ejecutar_script(nombre_script):
    if os.path.exists(nombre_script):
        print(f"\n--- Ejecutando {nombre_script}... ---")
        subprocess.run(["python", nombre_script])
    else:
        print(f"\n[ERROR] No se encuentra el archivo {nombre_script}")

def menu():
    print("\n=== DASHBOARD DE CONTROL ===")
    print("1. Ejecutar Organizador de Archivos")
    print("2. Ver Resumen de Gastos")
    print("3. Consultar Clima CDMX")
    print("4. Ejecutar Monitor de Precios")
    print("5. Salir")
    return input("Selecciona una opción: ")

def main():
    while True:
        opcion = menu()
        if opcion == "1": ejecutar_script("organizador.py")
        elif opcion == "2": ejecutar_script("gastos.py")
        elif opcion == "3": ejecutar_script("clima_scraper.py")
        elif opcion == "4": ejecutar_script("monitor_precios.py")
        elif opcion == "5": break
        else: print("Opción inválida.")

if __name__ == "__main__":
    main()