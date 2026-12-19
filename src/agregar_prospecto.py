import csv
from datetime import date
from pathlib import Path

archivo = Path("data/prospectos.csv")
campos = ["negocio", "canal", "estado", "fecha_contacto", "fecha_seguimiento", "nota"]
estados = ["contactado", "respondio", "interesado", "seguimiento", "descartado", "cliente"]

negocio = input("Negocio: ").strip()
canal = input("Canal (Facebook/Instagram/WhatsApp): ").strip()
estado = input("Estado (contactado/respondio/interesado/seguimiento/descartado/cliente): ").strip().lower()
fecha_contacto = input("Fecha de contacto AAAA-MM-DD (Enter = hoy): ").strip() or date.today().isoformat()
fecha_seguimiento = input("Fecha de seguimiento AAAA-MM-DD: ").strip()
nota = input("Nota: ").strip()

if not negocio:
    print("Falta el negocio.")
    raise SystemExit

if estado not in estados:
    print("Estado no valido. Usa uno de:", ", ".join(estados))
    raise SystemExit

try:
    date.fromisoformat(fecha_contacto)
    if fecha_seguimiento:
        date.fromisoformat(fecha_seguimiento)
except ValueError:
    print("Fecha no valida. Usa formato AAAA-MM-DD.")
    raise SystemExit

nuevo = not archivo.exists()
with archivo.open("a", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=campos)
    if nuevo:
        writer.writeheader()
    writer.writerow({
        "negocio": negocio,
        "canal": canal,
        "estado": estado,
        "fecha_contacto": fecha_contacto,
        "fecha_seguimiento": fecha_seguimiento,
        "nota": nota,
    })

print("Prospecto guardado:", negocio)
