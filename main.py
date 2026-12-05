
from funciones.registrar import registrar_expediente
from funciones.buscar import buscar_expediente
from funciones.mostrar import mostrar_expedientes
from funciones.ordenar import ordenar_expedientes
from funciones.almacenamiento import (
    cargar_expedientes,
    guardar_expedientes
)


# CARGAR EXPEDIENTES
expedientes = cargar_expedientes()


# MENU PRINCIPAL
def mostrar_menu():

    print("\n==========================================")
    print("           MESA DE PARTES DIGITAL")
    print('       IESTP "MANUEL AREVALO CACERES"')
    print("              LOS OLIVOS - LIMA")
    print("==========================================")

    print("\n              MENU PRINCIPAL")
    print("------------------------------------------")
    print("  1. Registrar expediente")
    print("  2. Buscar expediente por codigo")
    print("  3. Mostrar todos los expedientes")
    print("  4. Ordenar expedientes por codigo")
    print("  5. Salir del sistema")
    print("------------------------------------------")


# PROGRAMA PRINCIPAL
while True:

    mostrar_menu()

    opcion = input("\nSeleccione una opcion: ")

    if opcion == "1":

        registrar_expediente(expedientes)

        guardar_expedientes(expedientes)

        print("Datos almacenados correctamente.")

    elif opcion == "2":

        buscar_expediente(expedientes)

    elif opcion == "3":

        mostrar_expedientes(expedientes)

    elif opcion == "4":

        ordenar_expedientes(expedientes)

        guardar_expedientes(expedientes)

        print("Datos almacenados correctamente.")

    elif opcion == "5":

        guardar_expedientes(expedientes)

        print("\nGracias por utilizar el sistema.")
        break

    else:

        print("\nOpcion incorrecta.")