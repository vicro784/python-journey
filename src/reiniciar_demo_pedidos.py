import csv
from datetime import date, timedelta
from pathlib import Path

archivo = Path("data/pedidos.csv")
hoy = date.today()

pedidos = [
    {
        "cliente": "Maria",
        "producto": "Caja de galletas",
        "fecha_entrega": (hoy - timedelta(days=1)).isoformat(),
        "estado": "pendiente",
        "telefono": "5550000001",
        "monto": "320",
    },
    {
        "cliente": "Ana",
        "producto": "Pastel de chocolate",
        "fecha_entrega": hoy.isoformat(),
        "estado": "pendiente",
        "telefono": "5550000002",
        "monto": "450",
    },
    {
        "cliente": "Luis",
        "producto": "Docena de donas",
        "fecha_entrega": (hoy + timedelta(days=1)).isoformat(),
        "estado": "pendiente",
        "telefono": "5550000003",
        "monto": "280",
    },
    {
        "cliente": "Carla",
        "producto": "Pan dulce surtido",
        "fecha_entrega": (hoy + timedelta(days=1)).isoformat(),
        "estado": "pendiente",
        "telefono": "5550000004",
        "monto": "350",
    },
    {
        "cliente": "Pedro",
        "producto": "Cafe para oficina",
        "fecha_entrega": (hoy + timedelta(days=3)).isoformat(),
        "estado": "pendiente",
        "telefono": "5550000005",
        "monto": "600",
    },
    {
        "cliente": "Sofia",
        "producto": "Tarta de fresa",
        "fecha_entrega": hoy.isoformat(),
        "estado": "entregado",
        "telefono": "5550000006",
        "monto": "500",
    },
]

campos = ["cliente", "producto", "fecha_entrega", "estado", "telefono", "monto"]

with archivo.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=campos)
    writer.writeheader()
    writer.writerows(pedidos)

print("Demo de pedidos reiniciada con datos de ejemplo.")
print("Atrasados: 1 | Hoy: 1 | Manana: 2 | Futuros: 1 | Entregados: 1")
