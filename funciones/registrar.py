# from datetime import datetime


# def registrar_expediente(expedientes):

#     print("\n===== REGISTRAR EXPEDIENTE =====")

#     # VALIDAR DNI
#     dni = input("Ingrese DNI: ").strip()

#     if len(dni) != 8 or not dni.isdigit():
#         print("Error: El DNI debe tener 8 digitos.")
#         return

#     # VALIDAR NOMBRE
#     nombre = input("Ingrese nombres y apellidos: ").strip()

#     if nombre == "":
#         print("Error: El nombre no puede estar vacio.")
#         return

#     # TIPO DE DOCUMENTO
#     print("\nTIPO DE DOCUMENTO")
#     print("1. Solicitud")
#     print("2. Oficio")
#     print("3. Carta")
#     print("4. Reclamo")

#     opcion = input("Seleccione el tipo: ")

#     if opcion == "1":
#         tipo = "Solicitud"
#     elif opcion == "2":
#         tipo = "Oficio"
#     elif opcion == "3":
#         tipo = "Carta"
#     elif opcion == "4":
#         tipo = "Reclamo"
#     else:
#         print("Tipo de documento no valido.")
#         return

#     # VALIDAR ASUNTO
#     asunto = input("Ingrese el asunto: ").strip()

#     if asunto == "":
#         print("El asunto no puede estar vacio.")
#         return

#     # GENERAR CODIGO AUTOMATICO
#     mayor = 0

#     for exp in expedientes:

#         numero = int(exp["codigo"][3:])

#         if numero > mayor:
#             mayor = numero

#     codigo = "EXP" + str(mayor + 1).zfill(4)

#     # CREAR EXPEDIENTE
#     nuevo_expediente = {
#         "codigo": codigo,
#         "dni": dni,
#         "nombre": nombre,
#         "tipo": tipo,
#         "asunto": asunto,
#         "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
#         "estado": "RECIBIDO"
#     }

#     expedientes.append(nuevo_expediente)

#     print("\nExpediente registrado correctamente.")
#     print("Codigo asignado:", codigo)







from datetime import datetime


def registrar_expediente(expedientes):

    print("\n==========================================")
    print("           REGISTRAR EXPEDIENTE")
    print("==========================================")

    # GENERAR CODIGO AUTOMATICO
    mayor = 1000

    for exp in expedientes:

        numero = int(exp["codigo"])

        if numero > mayor:
            mayor = numero

    codigo = str(mayor + 1)

    # OBTENER FECHA ACTUAL
    fecha = datetime.now().strftime("%d/%m/%Y")

    print("\n-> Codigo de Expediente asignado automaticamente: [", codigo, "]")
    print("Fecha de registro:", fecha)

    # VALIDAR DNI
    dni = input("Ingrese DNI del solicitante (8 digitos): ").strip()

    if len(dni) != 8 or not dni.isdigit():
        print("Error: El DNI debe tener 8 digitos.")
        return

    # VALIDAR NOMBRES Y APELLIDOS
    nombre = input("Nombres y Apellidos completos: ").strip()

    if nombre == "":
        print("Error: El nombre no puede estar vacio.")
        return

    # VALIDAR CONDICION
    print("\nCONDICION DEL SOLICITANTE")
    print("1. Estudiante")
    print("2. Egresado")
    print("3. Egresada")

    opcion = input("Seleccione su condicion: ")

    if opcion == "1":
        condicion = "Estudiante"
    elif opcion == "2":
        condicion = "Egresado"
    elif opcion == "3":
        condicion = "Egresada"
    else:
        print("Condicion no valida.")
        return

    # VALIDAR SUMILLA
    sumilla = input("Sumilla / Asunto: ").strip()

    if sumilla == "":
        print("Error: La sumilla no puede estar vacia.")
        return

    # VALIDAR CANTIDAD DE FOLIOS
    try:
        folios = int(input("Cantidad de folios adjuntos: "))

        if folios <= 0:
            print("Error: La cantidad de folios debe ser mayor a cero.")
            return

    except ValueError:
        print("Error: Ingrese una cantidad valida de folios.")
        return

    # CREAR EXPEDIENTE
    nuevo_expediente = {
        "codigo": codigo,
        "fecha": fecha,
        "dni": dni,
        "nombre": nombre,
        "condicion": condicion,
        "sumilla": sumilla,
        "folios": folios
    }

    expedientes.append(nuevo_expediente)

    # MOSTRAR CARGO DIGITAL
    print("\n")
    print("==========================================")
    print(">>> EXPEDIENTE REGISTRADO SATISFACTORIAMENTE <<<")
    print("==========================================")

    print("Cargo Digital N° :", codigo)
    print("Fecha            :", fecha)
    print("Solicitante      :", nombre, "(" + condicion + ")")
    print("Tramite          :", sumilla)
    print("Total folios     :", folios)

    print("--------------------------------------------")