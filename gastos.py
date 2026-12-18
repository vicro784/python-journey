import csv
from pathlib import Path

def procesar_gastos():
    archivo_csv = Path("gastos.csv")
    
    # Si no existe el archivo de gastos, lo creamos con datos de ejemplo
    if not archivo_csv.exists():
        datos_ejemplo = [
            ["Fecha", "Categoria", "Monto"],
            ["2026-12-01", "Comida", "150.50"],
            ["2026-12-02", "Transporte", "45.00"],
            ["2026-12-03", "Comida", "85.20"],
            ["2026-12-05", "Educacion", "350.00"],
            ["2026-12-07", "Transporte", "60.00"],
            ["2026-12-10", "Entretenimiento", "200.00"],
        ]
        with open(archivo_csv, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(datos_ejemplo)
        print("Se creó un archivo 'gastos.csv' de ejemplo.")

    # Leer y procesar los datos
    totales_por_categoria = {}
    gasto_total = 0.0

    with open(archivo_csv, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for fila in reader:
            categoria = fila["Categoria"]
            monto = float(fila["Monto"])
            
            gasto_total += monto
            totales_por_categoria[categoria] = totales_por_categoria.get(categoria, 0.0) + monto

    # Mostrar resultados limpios
    print("\n--- RESUMEN DE GASTOS ---")
    for cat, total in totales_por_categoria.items():
        print(f"  {cat}: ${total:.2f}")
    print("-" * 25)
    print(f"  TOTAL GENERAL: ${gasto_total:.2f}\n")

if __name__ == "__main__":
    procesar_gastos()