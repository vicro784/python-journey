import csv
from datetime import date, timedelta
from pathlib import Path

archivo = Path("data/pedidos.csv")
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

print("Recordatorios de pedidos")
mostrar("Atrasados", atrasados)
mostrar("Hoy", hoy_pedidos)
mostrar("Mañana", manana_pedidos)
mostrar("Futuros", futuros)

print("\nMensajes listos para enviar:")
for p in hoy_pedidos:
    print(f"Hola {p['cliente']}, tu pedido de {p['producto']} es para hoy. ¿A qué hora pasas por él?")
for p in manana_pedidos:
    print(f"Hola {p['cliente']}, te recuerdo tu pedido de {p['producto']} para mañana.")
for p in atrasados:
    print(f"Hola {p['cliente']}, tu pedido de {p['producto']} estaba para el {p['fecha_entrega']}. ¿Quieres que lo reagendemos?")
