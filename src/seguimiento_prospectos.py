import csv
from collections import Counter
from datetime import date
from pathlib import Path

archivo_real = Path("data/prospectos.csv")
archivo = archivo_real if archivo_real.exists() else Path("data/prospectos_ejemplo.csv")
hoy = date.today()

with archivo.open(encoding="utf-8-sig", newline="") as f:
    prospectos = list(csv.DictReader(f))

print("SEGUIMIENTO DE PROSPECTOS DOMEVA")
print("Archivo:", archivo)
print("Total:", len(prospectos))
print()

conteo = Counter(p["estado"] for p in prospectos)
for estado, cantidad in sorted(conteo.items()):
    print(f"{estado}: {cantidad}")

print("\nSEGUIMIENTO PARA HOY O ATRASADO:")
encontrados = 0
for p in prospectos:
    if not p["fecha_seguimiento"]:
        continue
    fecha = date.fromisoformat(p["fecha_seguimiento"])
    if fecha <= hoy and p["estado"] not in ("descartado", "cliente"):
        print(f"- {p['negocio']} | {p['canal']} | {p['estado']} | {fecha} | {p['nota']}")
        encontrados += 1

if encontrados == 0:
    print("- Nada para hoy. Revisa respuestas sin mandar mensajes en masa.")

print("\nPROXIMOS SEGUIMIENTOS:")
for p in sorted(prospectos, key=lambda x: x["fecha_seguimiento"]):
    if p["fecha_seguimiento"] and date.fromisoformat(p["fecha_seguimiento"]) > hoy:
        print(f"- {p['fecha_seguimiento']} | {p['negocio']} | {p['estado']}")
