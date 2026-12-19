import csv
from datetime import date
from pathlib import Path

archivo = Path("data/prospectos.csv")
campos = ["negocio", "canal", "estado", "fecha_contacto", "fecha_seguimiento", "nota"]
estados = ["contactado", "respondio", "interesado", "seguimiento", "descartado", "cliente"]

if not archivo.exists():
    print("No existe data/prospectos.csv")
    raise SystemExit

with archivo.open(encoding="utf-8-sig", newline="") as f:
    prospectos = list(csv.DictReader(f))

for i, p in enumerate(prospectos, start=1):
    print(f"{i}. {p['negocio']} | {p['estado']} | seguimiento: {p['fecha_seguimiento']}")

try:
    numero = int(input("\nNumero del prospecto: "))
    prospecto = prospectos[numero - 1]
except (ValueError, IndexError):
    print("Numero no valido.")
    raise SystemExit

nuevo_estado = input("Nuevo estado (contactado/respondio/interesado/seguimiento/descartado/cliente): ").strip().lower()
nueva_fecha = input("Nueva fecha de seguimiento AAAA-MM-DD (Enter = mantener): ").strip()
nueva_nota = input("Nueva nota (Enter = mantener): ").strip()

if nuevo_estado not in estados:
    print("Estado no valido. Usa uno de:", ", ".join(estados))
    raise SystemExit

if nueva_fecha:
    try:
        date.fromisoformat(nueva_fecha)
    except ValueError:
        print("Fecha no valida. Usa formato AAAA-MM-DD.")
        raise SystemExit
    prospecto["fecha_seguimiento"] = nueva_fecha

prospecto["estado"] = nuevo_estado
if nueva_nota:
    prospecto["nota"] = nueva_nota

with archivo.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=campos)
    writer.writeheader()
    writer.writerows(prospectos)

print("Actualizado:", prospecto["negocio"], "->", prospecto["estado"])
