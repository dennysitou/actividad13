estudiantes = {}

def mostrar_menu():
    print("1. Agregar estudiante")
    print("2. Agregar curso con nota")
    print("3. Consultar estudiante")
    print("4. Calcular promedio de estudiante")
    print("5. Verificar aprobación")
    print("6. Mostrar todos los estudiantes")
    print("7. Salir")

def agregar_estudiante():
    print("\n--- Agregar Estudiante ---")

    while True:
        id_est = input("Ingrese ID del estudiante: ")
        if id_est in estudiantes:
            print("Error! Ya existe un estudiante con ese ID")
        else:
            break

    nombre = input("Nombre completo: ")
    carrera = input("Carrera: ")

    estudiantes[id_est] = {
        'nombre': nombre,
        'carrera': carrera,
        'cursos': {}
    }
    print(f"Estudiante {nombre} agregado correctamente!")