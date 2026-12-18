import json
import os

def cargar_tareas():
    if os.path.exists("tareas.json"):
        with open("tareas.json", "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_tareas(tareas):
    with open("tareas.json", "w", encoding="utf-8") as f:
        json.dump(tareas, f, indent=4)

def mostrar_menu():
    print("\n--- GESTOR DE TAREAS ---")
    print("1. Ver tareas")
    print("2. Agregar tarea")
    print("3. Marcar tarea como completada")
    print("4. Salir")
    return input("Elige una opciÃ³n: ")

def main():
    tareas = cargar_tareas()
    
    while True:
        opcion = mostrar_menu()
        
        if opcion == "1":
            if not tareas:
                print("\nNo hay tareas pendientes.")
            else:
                print("\n--- LISTA DE TAREAS ---")
                for i, t in enumerate(tareas):
                    status = "[X]" if t["completada"] else "[ ]"
                    print(f"{i + 1}. {status} {t['nombre']}")
        
        elif opcion == "2":
            nombre = input("Nombre de la tarea: ")
            tareas.append({"nombre": nombre, "completada": False})
            guardar_tareas(tareas)
            print("Tarea agregada.")
            
        elif opcion == "3":
            if not tareas:
                print("No hay tareas para marcar.")
                continue
            try:
                idx = int(input("NÃºmero de tarea: ")) - 1
            except ValueError:
                print("Escribe un numero, no letras.")
                continue
            if 0 <= idx < len(tareas):
                tareas[idx]["completada"] = True
                guardar_tareas(tareas)
                print("Tarea marcada como completada.")
            else: 
                print("NÃºmero no vÃ¡lido.")
                
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("OpciÃ³n no vÃ¡lida.")

if __name__ == "__main__":
    main()
