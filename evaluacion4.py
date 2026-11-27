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


def buscar_estudiante(estudiantes, nombre_buscado):

    for i in range(len(estudiantes)):

        if estudiantes[i]["nombre"] == nombre_buscado:

            return i

    return -1


def eliminar_estudiante(estudiantes):

    nombre = input("Nombre del estudiante a eliminar: ").strip()

    posicion = buscar_estudiante(estudiantes, nombre)

    if posicion != -1:

        estudiantes.pop(posicion)

        print("Estudiante eliminado.")

    else:

        print("El estudiante '" + nombre + "' no se encuentra registrado.")


def actualizar_estados(estudiantes):

    for estudiante in estudiantes:

        if estudiante["nota"] >= 4.0:

            estudiante["aprobado"] = True

        else:

            estudiante["aprobado"] = False


def mostrar_estudiantes(estudiantes):

    actualizar_estados(estudiantes)

    if len(estudiantes) == 0:

        print("No hay estudiantes registrados.")

        return

    print("\n=== LISTA DE ESTUDIANTES ===\n")

    for estudiante in estudiantes:

        print("Nombre:", estudiante["nombre"])

        print("Edad:", estudiante["edad"])

        print("Nota:", estudiante["nota"])

        if estudiante["aprobado"]:

            print("Estado: APROBADO")

        else:

            print("Estado: REPROBADO")

        print("*********************************************")


def main():

    estudiantes = []

    opcion = 0

    while opcion != 6:

        mostrar_menu()

        opcion = leer_opcion()

        if opcion == 1:

            agregar_estudiante(estudiantes)

        elif opcion == 2:

            nombre = input("Nombre del estudiante a buscar: ").strip()

            posicion = buscar_estudiante(estudiantes, nombre)

            if posicion != -1:

                print("Estudiante encontrado en la posición", posicion)

                print("Nombre:", estudiantes[posicion]["nombre"])

                print("Edad:", estudiantes[posicion]["edad"])

                print("Nota:", estudiantes[posicion]["nota"])

                print("Aprobado:", estudiantes[posicion]["aprobado"])

            else:

                print("El estudiante '" + nombre + "' no se encuentra registrado.")

        elif opcion == 3:

            eliminar_estudiante(estudiantes)

        elif opcion == 4:

            actualizar_estados(estudiantes)

            print("Estados actualizados.")

        elif opcion == 5:

            mostrar_estudiantes(estudiantes)

        elif opcion == 6:

            print("Gracias por usar el sistema. Vuelva Pronto")


main()



JUSTIFICACION:

La función de buscar devuelve -1 cuando no encuentra al estudiante, porque el 0

sí es una posición que existe (el primero de la lista) y así no me confundo.

La lista la paso como parámetro a las funciones y no como variable global,

porque así cada función usa solo lo que le mando y es más fácil encontrar errores.

"""
