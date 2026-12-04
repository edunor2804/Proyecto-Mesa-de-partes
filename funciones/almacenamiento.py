import os

ARCHIVO = "datos/expedientes.txt"


# CARGAR EXPEDIENTES
def cargar_expedientes():

    expedientes = []

    if os.path.exists(ARCHIVO):

        with open(ARCHIVO, "r", encoding="utf-8") as archivo:

            for linea in archivo:

                datos = linea.strip().split("|")

                if len(datos) == 7:

                    expediente = {
                        "codigo": datos[0],
                        "fecha": datos[1],
                        "dni": datos[2],
                        "nombre": datos[3],
                        "condicion": datos[4],
                        "sumilla": datos[5],
                        "folios": int(datos[6])
                    }

                    expedientes.append(expediente)

    return expedientes


# GUARDAR EXPEDIENTES
def guardar_expedientes(expedientes):

    with open(ARCHIVO, "w", encoding="utf-8") as archivo:

        for exp in expedientes:

            linea = (
                exp["codigo"] + "|" +
                exp["fecha"] + "|" +
                exp["dni"] + "|" +
                exp["nombre"] + "|" +
                exp["condicion"] + "|" +
                exp["sumilla"] + "|" +
                str(exp["folios"]) + "\n"
            )

            archivo.write(linea)