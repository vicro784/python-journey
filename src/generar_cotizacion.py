from pathlib import Path

print("Generador de cotizacion")
cliente = input("Cliente: ")

productos = []
while True:
    producto = input("\nProducto (Enter para terminar): ")
    if producto == "":
        break
    cantidad = int(input("Cantidad: "))
    precio = float(input("Precio unitario: "))
    productos.append((producto, cantidad, precio))

subtotal = sum(cantidad * precio for _, cantidad, precio in productos)
descuento = float(input("\nDescuento en pesos: ") or 0)
total = subtotal - descuento

lineas = []
lineas.append(f"Cotizacion para {cliente}")
lineas.append("")
for producto, cantidad, precio in productos:
    lineas.append(f"- {producto}: {cantidad} x ${precio:,.2f} = ${cantidad * precio:,.2f}")
lineas.append("")
lineas.append(f"Subtotal: ${subtotal:,.2f}")
lineas.append(f"Descuento: ${descuento:,.2f}")
lineas.append(f"Total: ${total:,.2f}")

texto = "\n".join(lineas)
print("\n" + texto)

Path("cotizacion.txt").write_text(texto, encoding="utf-8")
print("\nCotizacion guardada en cotizacion.txt")
