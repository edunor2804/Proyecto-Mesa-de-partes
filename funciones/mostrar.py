import os


def recortar(texto, maximo):
    texto = str(texto)
    if len(texto) > maximo:
        return texto[:maximo - 3] + "..."
    return texto


# SUMA RECURSIVA DE TASAS (tema 7: recursividad aplicada a arreglos)
def sumar_tasas(expedientes, i=0):
    if i == len(expedientes):          # caso base: ya no quedan expedientes
        return 0
    return expedientes[i]["tasa"] + sumar_tasas(expedientes, i + 1)   # caso recursivo


def mostrar_expedientes(expedientes):

    titulo = "LISTA DE EXPEDIENTES REGISTRADOS"

    os.system("cls" if os.name == "nt" else "clear")

    if len(expedientes) == 0:
        print("\n" + "=" * 60)
        print(titulo.center(60))
        print("=" * 60)
        print("\nNo hay expedientes registrados.")
        print("-" * 60)
        input("\nPresione Enter para Regresar al Menu Principal...")
        os.system("cls" if os.name == "nt" else "clear")
        return

    # (encabezado, clave, alineacion, ancho maximo)
    columnas = [
        ("No",          None,      ">", 3),
        ("CODIGO",      "codigo",  "<", 8),
        ("FECHA",       "fecha",   "<", 10),
        ("SOLICITANTE", "nombre",  "<", 22),
        ("TRAMITE",     "sumilla", "<", 32),
        ("FOLIOS",      "folios",  ">", 6),
        ("MONTO S/",    "tasa",    ">", 9),
    ]

    filas = []
    for i, exp in enumerate(expedientes, start=1):
        fila = []
        for _, clave, _, maximo in columnas:
            if clave is None:
                fila.append(str(i))
            elif clave == "tasa":
                fila.append("{:.2f}".format(exp[clave]))
            else:
                fila.append(recortar(exp[clave], maximo))
        filas.append(fila)

    anchos = []
    for idx, (encabezado, _, _, _) in enumerate(columnas):
        mayor = max(len(f[idx]) for f in filas)
        anchos.append(max(len(encabezado), mayor))

    separador = "+" + "+".join("-" * (a + 2) for a in anchos) + "+"
    ancho_total = len(separador)

    print("\n" + "=" * ancho_total)
    print(titulo.center(ancho_total))
    print("=" * ancho_total)
    print(separador)
    print("|" + "|".join(
        " " + col[0].center(anchos[i]) + " " for i, col in enumerate(columnas)
    ) + "|")
    print(separador)

    for fila in filas:
        print("|" + "|".join(
            " " + format(v, columnas[i][2] + str(anchos[i])) + " "
            for i, v in enumerate(fila)
        ) + "|")

    print(separador)
    print("\nTotal de expedientes registrados:", len(expedientes))
    print("Monto total pagado : S/ {:.2f}".format(sumar_tasas(expedientes)))
    print("=" * ancho_total)

    input("\nPresione Enter para Regresar al Menu Principal...")
    os.system("cls" if os.name == "nt" else "clear")