tareas = []

# OPCION 1 : AGREGAR TAREA
def agregar_tareas():
    descripcion = input("Escribe la descripción de la tarea: \n")
    nueva_tarea = {
        "descripcion": descripcion,
        "completada": False
    }
    tareas.append(nueva_tarea)
    print("\n ✔ Tarea agregada exitosamente.\n")


# OPCION 2 : VER TAREA
def ver_tareas():
    if len(tareas) == 0 :
        print ("\n No hay tareas registradas \n")
        return
    
    print("\n--- Lista de Tareas ---")
    for i, tarea in enumerate(tareas, start=1):
        estado = "Completada" if tarea["completada"] else "Pendiente"
        print(f"{i}. {tarea['descripcion']} - [{estado}]")
    print("----------------------- \n\n")
    

# OPCION 3 : MARCAR TAREA COMPLETADA
def completar_tarea():
    ver_tareas() #primero mostrar todas las tareas

    if len(tareas) == 0 :
        print ("\n No hay tareas registradas \n")
        return
    try:
        num = int(input("Número de la tarea para marcar completada: "))
        indice = num - 1

        if indice < 0 or indice >= len(tareas):
            print("❌ Número inválido.\n")
            return
        
        tareas[indice]["completada"] = True
        print("\n ✔ Tarea marcada como completada.\n")

    except ValueError:
        print("❌ Debes ingresar un número.\n") #para no aceptar letras/signos


# OPCION 4 : ELIMINAR TAREA
def eliminar_tarea():
    if len(tareas) == 0 :
        print ("\n No hay tareas para eliminar \n")
        return
    
    print("\n--- Eliminar Tarea ---")
    for i, tarea in enumerate(tareas, start=1):
        estado = "Completada" if tarea["completada"] else "Pendiente"
        print(f"{i}. {tarea['descripcion']} - [{estado}]")
    print("----------------------- \n\n")
    
    try:
        indice = int(input("\nIngresa el número de la tarea que deseas eliminar: "))-1
        if 0 <= indice < len(tareas):
            tarea_eliminada = tareas.pop(indice)
            print(f"\nTarea eliminada: {tarea_eliminada['descripcion']}\n")
        else:
            print("\nNúmero inválido. Intenta nuevamente.\n")
    except ValueError:
        print("\nDebes ingresar un número válido.\n")

# MENÚ PRINCIPAL
print("--- Gestor de Tareas ---")

while True:
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Salir")
    
    option=input( "\n Elige una opción:\n")
    
    match option:
        
        case "5":
            print("Saliendo del programa...")
            break
        case "1":
            agregar_tareas();
        case "2":
            ver_tareas();
        case "3":
            completar_tarea();
        case "4":
            eliminar_tarea();
        case _:
            print("❌ Opción no válida.\n")
        