import csv
from pathlib import Path

archivo = Path("data/inventario.csv")

bajos = []
valor_total = 0

with archivo.open(newline="", encoding="utf-8-sig") as f:
    lector = csv.DictReader(f)
    for producto in lector:
        cantidad = int(producto["cantidad"])
        minimo = int(producto["minimo"])
        precio = float(producto["precio"])
        valor_total += cantidad * precio

        if cantidad <= minimo:
            bajos.append(producto)

print("Control de inventario")
print(f"Valor total en inventario: ${valor_total:,.2f}")

print(f"\nProductos bajos: {len(bajos)}")
for p in bajos:
    print(f"- {p['producto']}: quedan {p['cantidad']} | minimo {p['minimo']}")
