
# TAREA 3 - ESCENARIO 1
# Consulta segura de registros BME680
# Estudiante: Erik Rodriguez

registros_bme680 = {
    "0x60": {
        "nombre": "Calibracion de temperatura",
        "status": "Disponible",
        "calib_val": 27504,
        "limit": 30000
    },
    "0x61": {
        "nombre": "Calibracion de presion",
        "status": "Disponible",
        "calib_val": 36477,
        "limit": 40000
    },
    "0x62": {
        "nombre": "Calibracion de humedad",
        "status": "Disponible",
        "calib_val": 29000,
        "limit": 35000
    }
}

MAX_CONSULTAS = 5
contador = 0

while contador < MAX_CONSULTAS:

    print("\nCONSULTA DE REGISTROS BME680")
    registro = input(
        "Ingrese la direccion (0x60, 0x61, 0x62) o SALIR: "
    ).strip()

    if registro.upper() == "SALIR":
        print("Programa finalizado.")
        break

    datos = registros_bme680.get(registro)

    if datos is not None:
        print("\nINFORMACION DEL REGISTRO")
        print("Nombre:", datos.get("nombre"))
        print("Estado:", datos.get("status"))
        print("Valor de calibracion:", datos.get("calib_val"))
        print("Limite:", datos.get("limit"))
    else:
        print("\nERROR: El registro solicitado no existe.")

    contador += 1

if contador >= MAX_CONSULTAS:
    print("\nLimite maximo de consultas alcanzado.")
