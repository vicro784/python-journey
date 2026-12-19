import csv
from pathlib import Path

archivo = Path("data/pedidos.csv")

with archivo.open(newline="", encoding="utf-8-sig") as f:
    lector = csv.DictReader(f)
    campos = lector.fieldnames
    pedidos = list(lector)

pendientes = [p for p in pedidos if p["estado"] != "entregado"]

print("Pedidos pendientes:")
for i, p in enumerate(pendientes, start=1):
    print(f"{i}. {p['cliente']} - {p['producto']} - {p['fecha_entrega']}")

numero = int(input("\nNumero de pedido entregado: "))
elegido = pendientes[numero - 1]
elegido["estado"] = "entregado"

with archivo.open("w", newline="", encoding="utf-8") as f:
    escritor = csv.DictWriter(f, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(pedidos)

print(f"Marcado como entregado: {elegido['cliente']} - {elegido['producto']}")
