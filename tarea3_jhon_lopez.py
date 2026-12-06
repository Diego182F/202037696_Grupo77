# -*- coding: utf-8 -*-
# Autor: John Francisco López
# Fecha: 21/10/2026
# Curso: Lenguajes Interpretados
# ESCENARIO 2: Giroscopio e Inclinómetro de Maquinaria Pesada (MPU6050)
# Script de Consulta Segura con método .get()

registro_mpu = {
    "0x3B_X": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },

    "0x3B_Y": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },

    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },

    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100
    }
}

MAX_INTENTOS = 5
intentos = 0

print("=== CONSULTA SEGURA DE REGISTROS MPU6050 ===")

while intentos < MAX_INTENTOS:

    clave = input(
        "\nIngrese dirección hexadecimal o nombre de registro: ").strip()
    intentos += 1

    resultado = registro_mpu.get(clave)

    if not resultado:
        resultado = next(
            (
                v for v in registro_mpu.values()
                if v.get("register_name") == clave
            ),
            None
        )

    if resultado:
        print("\nResultado encontrado:")

        for k, v in resultado.items():
            print(f"{k}: {v}")

        break

    else:
        print("Registro no encontrado. Intente nuevamente.")

if intentos == MAX_INTENTOS and not resultado:
    print("\nLímite de intentos alcanzado. Finalizando consulta segura.")
