import csv
from collections import Counter
from pathlib import Path

archivo = Path("data/pedidos.csv")

total_entregado = 0
total_pendiente = 0
productos = Counter()
clientes = Counter()

with archivo.open(newline="", encoding="utf-8-sig") as f:
    lector = csv.DictReader(f)
    for pedido in lector:
        monto = float(pedido.get("monto", 0) or 0)
        productos[pedido["producto"]] += 1
        clientes[pedido["cliente"]] += 1

        if pedido["estado"] == "entregado":
            total_entregado += monto
        else:
            total_pendiente += monto

print("Reporte de ventas")
print(f"Total entregado: ${total_entregado:,.2f}")
print(f"Total pendiente: ${total_pendiente:,.2f}")
print(f"Total general: ${total_entregado + total_pendiente:,.2f}")

print("\nProductos mas pedidos:")
for producto, cantidad in productos.most_common():
    print(f"- {producto}: {cantidad}")

print("\nClientes frecuentes:")
for cliente, cantidad in clientes.most_common():
    print(f"- {cliente}: {cantidad} pedido(s)")
