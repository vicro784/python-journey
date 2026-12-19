import csv
from pathlib import Path

archivo = Path("data/pedidos.csv")

print("Agregar pedido nuevo")
cliente = input("Cliente: ")
producto = input("Producto: ")
fecha_entrega = input("Fecha de entrega (YYYY-MM-DD): ")
telefono = input("Telefono: ")
monto = input("Monto: ")

with archivo.open("a", newline="", encoding="utf-8") as f:
    escritor = csv.writer(f)
    escritor.writerow([cliente, producto, fecha_entrega, "pendiente", telefono, monto])

print(f"Pedido guardado: {cliente} - {producto} - {fecha_entrega}")
