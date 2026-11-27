def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        opcion = input("Elige una opción: ")
        if opcion.isdigit():
            opcion = int(opcion)
            if opcion >= 1 and opcion <= 6:
                return opcion
        print("Opción inválida, tiene que ser un número del 1 al 6.")
      

def validar_nombre(nombre):
    if nombre.strip() == "":
        return False
    return True


def validar_edad(edad):
    if edad.isdigit() and int(edad) > 0:
        return True
    return False


def validar_nota(nota):
    try:
        nota = float(nota)
    except ValueError:
        return False
    if nota >= 1.0 and nota <= 7.0:
        return True
    return False

def agregar_estudiante(estudiantes):
    nombre = input("Nombre del estudiante: ")
    edad = input("Edad del estudiante: ")
    nota = input("Nota del estudiante (1.0 a 7.0, usa punto): ")

    if not validar_nombre(nombre):
        print("Error: el nombre no puede estar vacío.")
        return
    if not validar_edad(edad):
        print("Error: la edad tiene que ser un número entero mayor que 0.")
        return
    if not validar_nota(nota):
        print("Error: la nota tiene que ser un número entre 1.0 y 7.0.")
        return
      
    estudiante = {
        "nombre": nombre.strip(),
        "edad": int(edad),
        "nota": float(nota),
        "aprobado": False
    }
    estudiantes.append(estudiante)
    print("Estudiante agregado.")



def main():
    estudiantes = []

    opcion = 0
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_estudiante(estudiantes)
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
        else:
            print("Esa opción todavía no está lista.")
main()
