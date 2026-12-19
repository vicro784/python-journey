import csv
from datetime import date, timedelta
from pathlib import Path

hoy = date.today()
manana = hoy + timedelta(days=1)

with Path("data/pedidos.csv").open(newline="", encoding="utf-8-sig") as f:
    pedidos = list(csv.DictReader(f))

pendientes = [p for p in pedidos if p["estado"] != "entregado"]
entregados = [p for p in pedidos if p["estado"] == "entregado"]
atrasados = [p for p in pendientes if date.fromisoformat(p["fecha_entrega"]) < hoy]
de_hoy = [p for p in pendientes if date.fromisoformat(p["fecha_entrega"]) == hoy]
de_manana = [p for p in pendientes if date.fromisoformat(p["fecha_entrega"]) == manana]

def total(lista):
    return sum(float(p.get("monto", 0) or 0) for p in lista)

with Path("data/inventario.csv").open(newline="", encoding="utf-8-sig") as f:
    inventario = list(csv.DictReader(f))

bajos = [p for p in inventario if int(p["cantidad"]) <= int(p["minimo"])]

lineas = []
lineas.append(f"Resumen del negocio - {hoy}")
lineas.append("")
lineas.append("Pedidos:")
lineas.append(f"- Atrasados: {len(atrasados)} | ${total(atrasados):,.2f}")
lineas.append(f"- Hoy: {len(de_hoy)} | ${total(de_hoy):,.2f}")
lineas.append(f"- Manana: {len(de_manana)} | ${total(de_manana):,.2f}")
lineas.append(f"- Pendientes total: {len(pendientes)} | ${total(pendientes):,.2f}")
lineas.append(f"- Entregados: {len(entregados)} | ${total(entregados):,.2f}")

if atrasados:
    lineas.append("")
    lineas.append("Contactar primero:")
    for p in atrasados:
        lineas.append(f"- {p['cliente']}: {p['producto']} | {p['telefono']}")

lineas.append("")
lineas.append("Inventario bajo:")
if bajos:
    for p in bajos:
        lineas.append(f"- {p['producto']}: quedan {p['cantidad']} | minimo {p['minimo']}")
else:
    lineas.append("- Todo bien, nada bajo.")

texto = "\n".join(lineas)
print(texto)
Path("resumen_dueno.txt").write_text(texto, encoding="utf-8")
print("\nResumen guardado en resumen_dueno.txt")
