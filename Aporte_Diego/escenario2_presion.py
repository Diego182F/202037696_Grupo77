# ==============================================
# PRUEBA 4 - CONDICIÓN CRÍTICA
# ESCENARIO 2 - RED DE GAS NATURAL
# ==============================================

# Valor inicial utilizado para la prueba
presion = 6.1

print("==============================================")
print("        PRUEBA 4 - CONDICIÓN CRÍTICA")
print("==============================================")
print(f"Presión inicial: {presion:.2f} Bar")
print()

# Máximo de 10 lecturas
for lectura in range(1, 11):

    print(f"Lectura {lectura}")
    print(f"Presión actual: {presion:.2f} Bar")

    # Condición crítica
    if presion >= 6.0:

        print("CRÍTICO: Presión igual o superior a 6.0 Bar.")
        print("Operación abortada por seguridad.")

        break

    # Presión insuficiente
    elif presion < 2.0:

        print("Acción: Inyectando gas a la red.")

        presion += 0.5

    # Presión nominal
    elif 2.0 <= presion <= 4.5:

        print("Acción: Flujo nominal estabilizado.")

        presion += 0.1

    # Sobrepresión
    else:

        print("Acción: Purga de emergencia abierta.")

        presion -= 0.8

    print("-" * 50)

print()
print("Fin de la prueba.")
