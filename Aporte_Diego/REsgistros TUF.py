
# CONSULTA SEGURA DE REGISTROS TUF-2000M
# Diego Armando Forero Hernández

# Diccionario con la información de los registros Modbus
modbus_tuf = {
    "0x01": {
        "nombre": "Caudal Instantaneo",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },

    "0x03": {
        "nombre": "Velocidad del Fluido",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },

    "0x09": {
        "nombre": "Totalizador Positivo",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

# Definir el número máximo de consultas permitidas
MAX_CONSULTAS = 5

# Inicializar el contador de consultas
contador = 0

# Ciclo principal del programa
while contador < MAX_CONSULTAS:

    print("\nCONSULTA DE REGISTROS MODBUS")

    # Solicitar al usuario la dirección del registro
    registro = input(
        "Ingrese la direccion (0x01, 0x03, 0x09) o escriba SALIR: "
    ).strip()

    # Verificar si el usuario desea finalizar el programa
    if registro.upper() == "SALIR":
        print("Programa finalizado.")
        break

    # Buscar el registro solicitado en el diccionario
    datos = modbus_tuf.get(registro)

    # Comprobar si el registro existe
    if datos:

        print("\n===== INFORMACION DEL REGISTRO =====")
        print("Nombre:", datos.get("nombre"))
        print("Unidad:", datos.get("unit"))
        print("Multiplicador:", datos.get("multiplier"))
        print("Tipo Modbus:", datos.get("modbus_type"))

    else:

        print("\nERROR:")
        print("El registro solicitado no existe.")

    # Incrementar el contador de consultas
    contador += 1

# Mostrar mensaje al finalizar el límite de consultas
print("\nLimite maximo de consultas alcanzado.")
