
from datetime import datetime
import os



# CATALOGO DE TRAMITES Y TASAS 2026
TASAS_TRAMITES_2026 = {
    1: {"concepto": "V° B° y Visación de Sílabos", "costo": 5.00},
    2: {"concepto": "Copia de Sílabos por Unidad Didáctica", "costo": 6.00},
    3: {"concepto": "Constancia de Egresado / Estudios / Matrícula", "costo": 20.00},
    4: {"concepto": "Certificado de estudios por Semestre (Modular)", "costo": 30.00},
    5: {"concepto": "Certificado de estudios I al VI Modular", "costo": 150.00},
    6: {"concepto": "Carpeta de Certificación Modular (Completa)", "costo": 120.00},
    7: {"concepto": "Carpeta de Evaluación EFSRT (Prácticas Módulos I-III)", "costo": 40.00},
    8: {"concepto": "Derecho de Titulación (Primera Opción)", "costo": 250.00}
}


# SELECCIONAR TRAMITE
def seleccionar_tramite():

    print("\n" + "=" * 90)
    print("       SUBMENÚ DE TRÁMITES Y TASAS DE RECAUDACIÓN - EJERCICIO 2026")
    print('                 IESTP "MANUEL ARÉVALO CÁCERES"')
    print("=" * 90)

    print(f"{'N°':<4} | {'CONCEPTO DE TRÁMITE':<65} | {'TASA (S/)':>10}")
    print("-" * 90)

    for num, datos in TASAS_TRAMITES_2026.items():
        print(f"{num:<4} | {datos['concepto']:<65} | S/ {datos['costo']:>7.2f}")

    print("=" * 90)

    # VALIDAR SELECCION
    while True:
        try:
            opcion = int(input("\nSeleccione el número del trámite (1-8): "))

            if opcion in TASAS_TRAMITES_2026:
                break

            print("Error: Seleccione un número del 1 al 8.")

        except ValueError:
            print("Error: Debe ingresar un número válido.")

    tramite = TASAS_TRAMITES_2026[opcion]["concepto"]
    costo = TASAS_TRAMITES_2026[opcion]["costo"]

    # SOLICITAR CANTIDAD PARA TRAMITES ESPECIFICOS
    if opcion in [1, 2, 4]:

        while True:
            try:
                cantidad = int(input(
                    "¿Cuántas unidades/semestres solicita?: "
                ))

                if cantidad > 0:
                    costo = costo * cantidad
                    tramite = tramite + " (Cantidad: " + str(cantidad) + ")"
                    break

                print("Error: La cantidad debe ser mayor a cero.")

            except ValueError:
                print("Error: Ingrese un número entero válido.")

    return tramite, costo


# REGISTRAR EXPEDIENTE
def registrar_expediente(expedientes):

    print("\n==========================================")
    print("           REGISTRAR EXPEDIENTE")
    print("==========================================")

    # GENERAR CODIGO AUTOMATICO
    mayor = 1000

    for exp in expedientes:

        codigo_anterior = exp["codigo"].replace("EXP", "")
        numero = int(codigo_anterior)

        if numero > mayor:
            mayor = numero

    codigo = str(mayor + 1)

    # OBTENER FECHA ACTUAL
    fecha = datetime.now().strftime("%d/%m/%Y")

    print("\n-> Código de Expediente asignado automáticamente: [", codigo, "]")
    print("Fecha de registro:", fecha)

    # VALIDAR DNI
    dni = input("Ingrese DNI del solicitante (8 dígitos): ").strip()

    if len(dni) != 8 or not dni.isdigit():
        print("Error: El DNI debe tener 8 dígitos.")
        return

    # VALIDAR NOMBRE
    nombre = input("Nombres y Apellidos completos: ").strip()

    if nombre == "":
        print("Error: El nombre no puede estar vacío.")
        return

    # VALIDAR CONDICION
    print("\nCONDICIÓN DEL SOLICITANTE")
    print("1. Estudiante")
    print("2. Egresada")
    print("3. Egresado")

    opcion = input("Seleccione su condición: ")

    if opcion == "1":
        condicion = "Estudiante"
    elif opcion == "2":
        condicion = "Egresada"
    elif opcion == "3":
        condicion = "Egresado"
    else:
        print("Condición no válida.")
        return

    # VALIDAR FOLIOS
    try:
        folios = int(input("Cantidad de folios adjuntos: "))

        if folios <= 0:
            print("Error: La cantidad de folios debe ser mayor a cero.")
            return

    except ValueError:
        print("Error: Ingrese una cantidad válida de folios.")
        return

    # SELECCIONAR TRAMITE Y CALCULAR MONTO
    tramite, tasa = seleccionar_tramite()
    print("Monto a Pagar    : S/ {:.2f}".format(tasa))

    # PREGUNTAR SI REALIZO EL PAGO
    pago = input("\n¿Realizo el pago? (SI / NO): ").strip().upper()

    if pago == "NO":
        print("\nAVISO: Debera realizar el pago de S/", f"{tasa:.2f}", "en el Banco de la Nacion")
        print("al numero de cuenta: 0000000008 antes de registrar su tramite.")
        return

    elif pago != "SI":
        print("Error: Respuesta no valida. Escriba SI o NO.")
        return

    # CREAR EXPEDIENTE
    nuevo_expediente = {
        "codigo": codigo,
        "fecha": fecha,
        "dni": dni,
        "nombre": nombre,
        "condicion": condicion,
        "sumilla": tramite,
        "folios": folios,
        "tasa": tasa
    }

    expedientes.append(nuevo_expediente)
     # LIMPIAR TERMINAL ANTES DE MOSTRAR EL CARGO
    os.system("cls" if os.name == "nt" else "clear")

    # MOSTRAR CARGO DIGITAL
    print("\n==========================================")
    print(">>> EXPEDIENTE REGISTRADO SATISFACTORIAMENTE <<<")
    print("==========================================")

    print("Cargo Digital N° :", codigo)
    print("Fecha            :", fecha)
    print("Solicitante      :", nombre, "(" + condicion + ")")
    print("Trámite          :", tramite)
    print("Total folios     :", folios)
    print("Monto Pagado    : S/ {:.2f}".format(tasa))




    print("--------------------------------------------")
    input("\nPresione Enter para Regresar al Menú Principal...")
    os.system("cls" if os.name == "nt" else "clear")
