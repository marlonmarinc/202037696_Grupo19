# Autor: Michael Antonio Herrera Zarate
# Codigo: 1054565683
# Fecha: Octubre 2026
# Tarea 3 - Mapeo de Datasheets a Diccionarios y Auditoria de Codigo
# Escenario 2: Giroscopio e Inclinometro de Maquinaria Pesada (Sensor MPU6050)

# Diccionario anidado limpio y sincronizado con el Datasheet
registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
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
        "bit_mask": 0x00,
        "sampling_rate": 100
    }
}

def consultar_registro():
    print("==================================================")
    print("   SISTEMA DE CONSULTA CONTINUA - MPU6050")
    print("   Escenario 2: Maquinaria Pesada")
    print("==================================================")
    print("Instruccion: Ingrese una direccion o escriba 'salir' para terminar.")
    
    # Bucle infinito que mantiene el programa preguntando hasta que escribas 'salir'
    while True:
        print("\n" + "-"*50)
        busqueda = input("Ingrese la direccion hexadecimal (ej. 0x3B, 0x3D, 0x6B): ").strip()
        
        # Condicion de salida
        if busqueda.lower() == 'salir':
            print("\nSaliendo del sistema de consulta... Hasta luego!")
            break
            
        # Uso seguro del metodo .get() para acceder al diccionario anidado
        registro = registro_mpu.get(busqueda)
        
        if registro:
            print("\n[EXITO] Registro encontrado en el mapa de memoria:")
            print(f"  - Direccion Hexadecimal: {busqueda}")
            print(f"  - Nombre del Registro:   {registro.get('register_name')}")
            print(f"  - Mascara de Bits:       {hex(registro.get('bit_mask'))}")
            print(f"  - Tasa de Muestreo:      {registro.get('sampling_rate')} Hz")
        else:
            print(f"\n[ERROR CONTROLADO] La direccion '{busqueda}' no pertenece al alcance del MPU6050.")
            print("Sugerencia: Intente nuevamente con '0x3B', '0x3D' o '0x6B'.")

    input("\nPresiona ENTER para cerrar la terminal...")

if __name__ == "__main__":
    consultar_registro()
