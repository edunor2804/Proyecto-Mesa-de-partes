import os

def _codigo_num(exp):
    return int(str(exp["codigo"]).replace("EXP", ""))


def esta_ordenada(expedientes):
    for i in range(len(expedientes) - 1):
        if _codigo_num(expedientes[i]) > _codigo_num(expedientes[i + 1]):
            return False
    return True


def busqueda_binaria_recursiva(expedientes, objetivo, izq, der):
    # Caso base 1: espacio de búsqueda vacío (no encontrado)
    if izq > der:
        return None

    medio = (izq + der) // 2
    codigo_medio = _codigo_num(expedientes[medio])

    # Caso base 2: código encontrado
    if codigo_medio == objetivo:
        return expedientes[medio]

    # Llamadas recursivas dividiendo el rango a la mitad
    if objetivo < codigo_medio:
        return busqueda_binaria_recursiva(expedientes, objetivo, izq, medio - 1)
    return busqueda_binaria_recursiva(expedientes, objetivo, medio + 1, der)


def buscar_expediente(expedientes):
    print("\n==========================================")
    print("           BUSCAR EXPEDIENTE")
    print("==========================================")

    if not expedientes:
        print("\nNo hay expedientes registrados.")
        input("\nPresione Enter para Regresar al Menú Principal...")
        os.system("cls" if os.name == "nt" else "clear")
        return

    entrada = input("\nIngrese el codigo del expediente: ").strip().replace("EXP", "")
    if not entrada.isdigit():
        print("\nError: El codigo debe ser un numero entero.")
        input("\nPresione Enter para Regresar al Menú Principal...")
        os.system("cls" if os.name == "nt" else "clear")
        return

    objetivo = int(entrada)

    # Garantizar precondición de orden ascendente antes de buscar
    if not esta_ordenada(expedientes):
        from funciones.ordenar import ordenar_expedientes
        ordenar_expedientes(expedientes)

    encontrado = busqueda_binaria_recursiva(expedientes, objetivo, 0, len(expedientes) - 1)

    os.system("cls" if os.name == "nt" else "clear")

    if encontrado:
        print("\n==========================================")
        print("         EXPEDIENTE ENCONTRADO")
        print("==========================================")
        print("Codigo de expediente :", encontrado["codigo"])
        print("Fecha de registro    :", encontrado["fecha"])
        print("DNI                  :", encontrado["dni"])
        print("Solicitante          :", encontrado["nombre"])
        print("Condicion            :", encontrado["condicion"])
        print("Tramite              :", encontrado["sumilla"])
        print("Cantidad de folios   :", encontrado["folios"])
        print("Monto Pagado         : S/ {:.2f}".format(encontrado["tasa"]))
    else:
        print("\n==========================================")
        print("        EXPEDIENTE NO ENCONTRADO")
        print("==========================================")
        print("No existe un expediente con el codigo:", entrada)

    print("------------------------------------------")
    input("\nPresione Enter para Regresar al Menú Principal...")
    os.system("cls" if os.name == "nt" else "clear")