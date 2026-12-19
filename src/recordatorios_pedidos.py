import csv
from datetime import date, timedelta
from pathlib import Path

archivo = Path("data/pedidos.csv")
salida = Path("mensajes_pedidos.txt")
hoy = date.today()
manana = hoy + timedelta(days=1)

hoy_pedidos = []
manana_pedidos = []
atrasados = []
futuros = []

with archivo.open(newline="", encoding="utf-8-sig") as f:
    lector = csv.DictReader(f)
    for pedido in lector:
        if pedido["estado"] == "entregado":
            continue

        fecha = date.fromisoformat(pedido["fecha_entrega"])

        if fecha < hoy:
            atrasados.append(pedido)
        elif fecha == hoy:
            hoy_pedidos.append(pedido)
        elif fecha == manana:
            manana_pedidos.append(pedido)
        else:
            futuros.append(pedido)

def mostrar(titulo, pedidos):
    print(f"\n{titulo}: {len(pedidos)}")
    for p in pedidos:
        print(f"- {p['cliente']}: {p['producto']} | {p['fecha_entrega']} | {p['telefono']}")

mensajes = []
for p in hoy_pedidos:
    mensajes.append(f"Hola {p['cliente']}, tu pedido de {p['producto']} es para hoy. ¿A qué hora pasas por él?")
for p in manana_pedidos:
    mensajes.append(f"Hola {p['cliente']}, te recuerdo tu pedido de {p['producto']} para mañana.")
for p in atrasados:
    mensajes.append(f"Hola {p['cliente']}, tu pedido de {p['producto']} estaba para el {p['fecha_entrega']}. ¿Quieres que lo reagendemos?")

print("Recordatorios de pedidos")
mostrar("Atrasados", atrasados)
mostrar("Hoy", hoy_pedidos)
mostrar("Mañana", manana_pedidos)
mostrar("Futuros", futuros)

print("\nMensajes listos para enviar:")
for mensaje in mensajes:
    print(mensaje)

salida.write_text("\n".join(mensajes), encoding="utf-8")
print(f"\nMensajes guardados en {salida}")

def total(pedidos):
    return sum(float(p.get("monto", 0) or 0) for p in pedidos)

print("\nResumen de dinero pendiente:")
print(f"Atrasados: ${total(atrasados):,.2f}")
print(f"Hoy: ${total(hoy_pedidos):,.2f}")
print(f"Mañana: ${total(manana_pedidos):,.2f}")
print(f"Futuros: ${total(futuros):,.2f}")
