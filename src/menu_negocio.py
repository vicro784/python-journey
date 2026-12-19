import subprocess
import sys

while True:
    print("\nSistema para negocios")
    print("1. Ver recordatorios de pedidos")
    print("2. Agregar pedido")
    print("3. Marcar pedido entregado")
    print("4. Revisar inventario")
    print("5. Generar cotizacion")
    print("6. Reporte de ventas")
    print("7. Tablero del negocio")
    print("8. Resumen para el dueno")
    print("0. Salir")
    opcion = input("\nElige una opcion: ")
    if opcion == "1":
        subprocess.run([sys.executable, "src/recordatorios_pedidos.py"])
    elif opcion == "2":
        subprocess.run([sys.executable, "src/agregar_pedido.py"])
    elif opcion == "3":
        subprocess.run([sys.executable, "src/marcar_entregado.py"])
    elif opcion == "4":
        subprocess.run([sys.executable, "src/revisar_inventario.py"])
    elif opcion == "5":
        subprocess.run([sys.executable, "src/generar_cotizacion.py"])
    elif opcion == "6":
        subprocess.run([sys.executable, "src/reporte_ventas.py"])
    elif opcion == "7":
        subprocess.run([sys.executable, "src/tablero_negocio.py"])
    elif opcion == "8":
        subprocess.run([sys.executable, "src/resumen_dueno.py"])
    elif opcion == "0":
        print("Saliendo...")
        break
    else:
        print("Opcion no valida")
