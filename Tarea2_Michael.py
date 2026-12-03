# CURSO: Lenguajes Interpretados
# CODIGO Y GRUPO: 202037696_19
# ESTUDIANTE: Michael Antonio Herrera Zarate
# ESCENARIO 4: Control de Flujo en Destiladora de Bioetanol (Flujometro Electromagnetico)

# Lectura del caudal inicial ingresado por el usuario
while True:
    try:
        caudal = float(input("Ingrese el caudal inicial de la destiladora (L/min): "))
        if caudal < 0:
            print("El caudal no puede ser negativo. Intente nuevamente.")
            continue
        break
    except ValueError:
        print("Error: Por favor ingrese un valor numerico valido.")

print(f"Iniciando monitoreo de control con caudal inicial: {caudal} L/min\n" + "-"*60)

# Bucle de control dinamico
for ciclo in range(50):
    if caudal > 25:
        print(f"Ciclo {ciclo+1}: VALIDACION: Lote descartado por turbulencia (Caudal: {caudal:.2f} L/min)")
        break
    elif caudal < 12:
        print(f"Ciclo {ciclo+1}: Ajuste: Abriendo electrovalvula de entrada (Caudal actual: {caudal:.2f} L/min)")
        caudal += 1.5
    elif caudal >= 12 and caudal <= 18:
        print(f"Ciclo {ciclo+1}: Ajuste: Caudal de destilacion en zona optima (Caudal actual: {caudal:.2f} L/min)")
        caudal += 0.1
    else:
        print(f"Ciclo {ciclo+1}: Ajuste: Cerrando compuerta por exceso de flujo (Caudal actual: {caudal:.2f} L/min)")
        caudal -= 2.0

input("Ejecucion finalizada. Presiona ENTER para salir...")

