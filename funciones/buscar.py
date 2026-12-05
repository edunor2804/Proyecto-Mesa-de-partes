import os
def buscar_expediente(expedientes):

    print("\n==========================================")
    print("          BUSCAR EXPEDIENTE")
    print("==========================================")

    # SOLICITAR CODIGO
    codigo = input("\nIngrese el codigo del expediente: ").strip()

    # BUSCAR EXPEDIENTE
    encontrado = None

    for exp in expedientes:

        if exp["codigo"] == codigo:
            encontrado = exp
            break
    # LIMPIAR TERMINAL ANTES DE MOSTRAR EL CARGO
    
    os.system("cls" if os.name == "nt" else "clear")

    # MOSTRAR RESULTADO
    if encontrado:

        print("\n==========================================")
        print("       EXPEDIENTE ENCONTRADO")
        print("==========================================")

        print("Codigo de expediente :", encontrado["codigo"])
        print("Fecha de registro    :", encontrado["fecha"])
        print("DNI                  :", encontrado["dni"])
        print("Solicitante          :", encontrado["nombre"])
        print("Condicion            :", encontrado["condicion"])
        print("Tramite              :", encontrado["sumilla"])
        print("Cantidad de folios   :", encontrado["folios"])
        print("Monto Pagado        : S/ {:.2f}".format(encontrado["tasa"]))

        print("------------------------------------------")
        input("\nPresione Enter para Regresar al Menú Principal...")
        os.system("cls" if os.name == "nt" else "clear")

    else:

        print("\n==========================================")
        print("       EXPEDIENTE NO ENCONTRADO")
        print("==========================================")
        print("No existe un expediente con el codigo:", codigo)
        print("------------------------------------------")

        input("\nPresione Enter para Regresar al Menú Principal...")
        os.system("cls" if os.name == "nt" else "clear")