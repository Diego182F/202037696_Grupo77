
# TAREA 2 - ESCENARIO 1
# Control de temperatura en autoclave
# Sensor MAX31855

temperatura = 100
sistema_activo = True
muestras = 0
max_muestras = 5

while sistema_activo and muestras < max_muestras:

    print(f"\nTemperatura actual: {temperatura} °C")

    # Parada de emergencia
    if temperatura > 130:
        print("ALERTA CRITICA: Parada de emergencia")
        sistema_activo = False

    # Calentamiento
    elif temperatura < 115:
        print("Estado: Calentando autoclave")
        temperatura += 2

    # Fase estable
    elif temperatura >= 115 and temperatura <= 121:
        print("Estado: Fase estable de esterilizacion")

    # Enfriamiento
    else:
        print("Estado: Enfriamiento activo")
        temperatura -= 2

    muestras += 1

print("\nSistema finalizado")
print("Temperatura final:", temperatura)
print("Muestras realizadas:", muestras)
