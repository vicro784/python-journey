import csv
from datetime import date, timedelta
from pathlib import Path

hoy = date.today()
manana = hoy + timedelta(days=1)

pedidos = []
with Path("data/pedidos.csv").open(newline="", encoding="utf-8-sig") as f:
    pedidos = list(csv.DictReader(f))

pendientes = [p for p in pedidos if p["estado"] != "entregado"]
entregados = [p for p in pedidos if p["estado"] == "entregado"]
atrasados = [p for p in pendientes if date.fromisoformat(p["fecha_entrega"]) < hoy]
de_hoy = [p for p in pendientes if date.fromisoformat(p["fecha_entrega"]) == hoy]
de_manana = [p for p in pendientes if date.fromisoformat(p["fecha_entrega"]) == manana]

def total(lista):
    return sum(float(p.get("monto", 0) or 0) for p in lista)

inventario = []
with Path("data/inventario.csv").open(newline="", encoding="utf-8-sig") as f:
    inventario = list(csv.DictReader(f))

bajos = [p for p in inventario if int(p["cantidad"]) <= int(p["minimo"])]

print("Tablero del negocio")
print(f"Fecha: {hoy}")
print("\nPedidos")
print(f"Atrasados: {len(atrasados)} | ${total(atrasados):,.2f}")
print(f"Hoy: {len(de_hoy)} | ${total(de_hoy):,.2f}")
print(f"Manana: {len(de_manana)} | ${total(de_manana):,.2f}")
print(f"Pendientes total: {len(pendientes)} | ${total(pendientes):,.2f}")
print(f"Entregados: {len(entregados)} | ${total(entregados):,.2f}")

print("\nInventario bajo")
if bajos:
    for p in bajos:
        print(f"- {p['producto']}: quedan {p['cantidad']} | minimo {p['minimo']}")
else:
    print("Todo bien, nada bajo.")

print("\nAccion recomendada")
if atrasados:
    print("Contactar pedidos atrasados primero.")
elif de_hoy:
    print("Confirmar pedidos de hoy.")
elif bajos:
    print("Reponer productos bajos.")
else:
    print("Todo bajo control.")
