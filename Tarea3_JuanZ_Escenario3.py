#Diccionario de registros
modbus_tuf = { 
   "0x01": {
       "unit": "m3/h", 
       "multiplier": 0.1, 
       "modbus_type": "Holding"
       }, 
   "0x03": {
       "unit": "m/s", 
       "multiplier": 0.01, 
       "modbus_type": "Input"
       }, 
   "0x09": {
       "unit": "m3", 
        "multiplier": 1.0, 
        "modbus_type": "Holding"
       } 
}

# Script de Consulta 
for i in range(3): 
    registro = input("Ingrese la dirección Hexadecimal: ").strip().lower() 
    
    # Consulta segura usando .get() 
    datos_registro = modbus_tuf.get(registro) 
    
    if datos_registro: 
        print(f" • Unidad de Medida: {datos_registro.get('unit')}") 
        print(f" • Factor de Escala: {datos_registro.get('multiplier')}") 
        print(f" • Tipo de Modbus: {datos_registro.get('modbus_type')}") 
    else: 
        print("Valor incorrecto, por favor intente de nuevo")