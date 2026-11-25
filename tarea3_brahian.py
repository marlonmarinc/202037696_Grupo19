# Escenario 1: Sensor de Calidad de Aire Industrial (BME680 - Protocolo I2C)
# Diccionario anidado estructurado y limpio
sensor_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Control numérico de memoria
intentos_maximos = 4
intentos_actuales = 0

# Ciclo de búsqueda controlado
while intentos_actuales < intentos_maximos:
    # Normalizamos la entrada con .strip().lower()
    direccion = input(
        f"\nIntento {intentos_actuales + 1}/{intentos_maximos}. "
        "Ingrese la direccion hexadecimal: "
    ).strip().lower()

    # Uso del método seguro .get()
    resultado = sensor_bme680.get(
        direccion,
        "La direccion ingresada no existe en el mapa de memoria."
    )

    if type(resultado) == dict:
        print(f">> Especificaciones encontradas para {direccion}:")
        for sub_clave, valor in resultado.items():
            print(f"   {sub_clave}: {valor}")
        # Finalizamos la búsqueda exitosa usando break
        break
    else:
        print(f">> {resultado}")
        # Incrementamos el contador solamente cuando la búsqueda falla
        intentos_actuales += 1

if intentos_actuales == intentos_maximos:
    print("\nLímite de consultas superado.")