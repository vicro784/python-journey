from datetime import datetime

nombre = input("¿Cómo te llamas? ").strip()
ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
mensaje = f"Hola {nombre}, hoy es {ahora}. Día 1 de tu viaje a Founder.\n"

with open("saludo_fecha.txt", "a", encoding="utf-8") as f:
    f.write(mensaje)

print(mensaje.strip())