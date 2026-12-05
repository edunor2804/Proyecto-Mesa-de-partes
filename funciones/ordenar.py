from funciones.mostrar import mostrar_expedientes


def ordenar_expedientes(expedientes):

    print("\n==========================================")
    print("       ORDENAR EXPEDIENTES POR CODIGO")
    print("==========================================")

    if len(expedientes) == 0:
        print("\nNo hay expedientes registrados para ordenar.")
        print("------------------------------------------")
        input("\nPresione Enter para Regresar al Menú Principal...")
        return

    # Ordenar los expedientes por su codigo (metodo burbuja)
    total = len(expedientes)

    for i in range(1, total):

        hubo_cambio = False

        for j in range(0, total - i):

            actual = int(expedientes[j]["codigo"].replace("EXP", ""))
            siguiente = int(expedientes[j + 1]["codigo"].replace("EXP", ""))

            # Si el actual es mayor que el siguiente, se intercambian
            if actual > siguiente:
                expedientes[j], expedientes[j + 1] = expedientes[j + 1], expedientes[j]
                hubo_cambio = True

        # Si no hubo cambios, ya esta ordenado
        if not hubo_cambio:
            break

    print("\nExpedientes ordenados correctamente.")

    # Mostrar la lista ya ordenada
    mostrar_expedientes(expedientes)