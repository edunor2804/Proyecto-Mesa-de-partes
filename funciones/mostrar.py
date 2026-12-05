

def mostrar_expedientes(expedientes):

    print("\n==========================================")
    print("       LISTA DE EXPEDIENTES REGISTRADOS")
    print("==========================================")

    if len(expedientes) == 0:
        print("\nNo hay expedientes registrados.")
        print("------------------------------------------")
        return

    for exp in expedientes:

        print("\nCodigo de expediente :", exp["codigo"])
        print("Fecha de registro    :", exp["fecha"])
        print("DNI                  :", exp["dni"])
        print("Solicitante          :", exp["nombre"])
        print("Condicion            :", exp["condicion"])
        print("Tramite              :", exp["sumilla"])
        print("Cantidad de folios   :", exp["folios"])
        print("Monto a pagar        : S/ {:.2f}".format(exp["tasa"]))

        print("------------------------------------------")

    print("\nTotal de expedientes registrados:", len(expedientes))
    print("==========================================")
