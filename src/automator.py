import time
import schedule
import subprocess
import os

def tarea_diaria():
    print("\n[🤖 BOT AUTOMÁTICO] Ejecutando rutina matutina...")
    
    # 1. Organizar descargas
    print("-> Ejecutando organizador de archivos...")
    subprocess.run(["python", "src/organizador.py"])
    
    # 2. Monitorear precios
    print("-> Ejecutando monitor de precios...")
    subprocess.run(["python", "src/monitor_precios.py"])
    
    print("[🤖 BOT AUTOMÁTICO] Rutina completada con éxito. Esperando al próximo ciclo...\n")

# Programar la tarea (puedes cambiar 'every().day.at("08:00")' por 'every(10).seconds' para probar ahorita mismo)
schedule.every(10).seconds.do(tarea_diaria)

print("=== SISTEMA DE AUTOMATIZACIÓN EN SEGUNDO PLANO ===" )
print("El bot está activo. (Presiona Ctrl + C para apagarlo cuando quieras)")

# Bucle infinito para mantener el script vivo
while True:
    schedule.run_pending()
    time.sleep(1)