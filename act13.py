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

def agregar_curso():
    print("\n--- Agregar Curso ---")

    id_est = input("ID del estudiante: ")
    if id_est not in estudiantes:
        print("Error! Estudiante no encontrado")
        return

    curso = input("Nombre del curso: ")

    while True:
        try:
            nota = float(input("Nota (0-100): "))
            if 0 <= nota <= 100:
                break
            print("La nota debe estar entre 0 y 100")
        except:
            print("Ingrese un numero valido")

    estudiantes[id_est]['cursos'][curso] = nota
    print(f"Curso {curso} agregado a {estudiantes[id_est]['nombre']}")

def consultar_estudiante():
    print("\n--- Conslutar estudiante ---")

    try:
        id_est = input("ID del estudiante: ")
        if id_est not in estudiantes:
            print("Error! Estudiante no encontrado")
            return

        est = estudiantes[id_est]
        print(f"\nID: {id_est}")
        print(f"Nombre: {est['nombre']}")
        print(f"Carrera: {est['carrera']}")

        if est['cursos']:
            print("\nCursos:")
            for curso, nota in est['cursos'].items():
                print(f"- {curso}: {nota}")
        else:
            print("\nNo tiene cursos registrados")
    except Exception as e:
        print("Error inesperado: ", e)


def calcular_promedio():
    print("\n--- Calcular Promedio ---")

    try:
        id_est = input("ID del estudiante: ")
        if id_est not in estudiantes:
            print("Error! Estudiante no encontrado")
            return

        cursos = estudiantes[id_est]['cursos']
        if not cursos:
            print("El estudiante no tiene cursos registrados")
            return

        suma = sum(cursos.values())
        promedio = suma / len(cursos)
        print(f"Promedio: {promedio}")
    except ZeroDivisionError:
        print("Error: División por cero - El estudiante no tiene cursos registrados")
    except Exception as e:
        print("Error inesperado: ", e)


def verificar_aprobacion():
    print("\n--- Verificar aprobacion ---")

    try:
        id_est = input("ID del estudiante: ")
        if id_est not in estudiantes:
            print("Error! Estudiante no encontrado")
            return

        cursos = estudiantes[id_est]['cursos']
        if not cursos:
            print("El estudiante no tiene cursos registrados")
            return

        aprobado = True
        for nota in cursos.values():
            if nota < 61:
                aprobado = False
                break

        if aprobado:
            print("Aprueba todos los cursos")
        else:
            print(" NO aprueba todos los cursos")
    except Exception as e:
        print("Error inesperado: ", e)


def mostrar_todos():
    print("\n--- Todos los estudiantes ---")

    try:
        if not estudiantes:
            print("No hay estudiantes registrados")
            return

        for id_est, datos in estudiantes.items():
            print(f"\nID: {id_est}")
            print(f"Nombre: {datos['nombre']}")
            print(f"Carrera: {datos['carrera']}")

            if datos['cursos']:
                print("Cursos:")
                for curso, nota in datos['cursos'].items():
                    print(f"- {curso}: {nota}")
            else:
                print("No tiene cursos registrados")
    except Exception as e:
        print("Error inesperado: ", e)


while True:
    try:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                agregar_estudiante()
            case "2":
                agregar_curso()
            case "3":
                consultar_estudiante()
            case "4":
                calcular_promedio()
            case "5":
                verificar_aprobacion()
            case "6":
                mostrar_todos()
            case "7":
                print("Saliendo...")
                break
            case _:
                print("Opcion no valida, intente nuevamente")

    except Exception as e:
        print("Error inesperado: ", e)

