import importlib

MODULOS = {
    "1": ("Tarea 2 - Juan Zapata (Escenario 1)", "Tarea2_JuanZ_Escenario1"),
    "2": ("Tarea 3 - Juan Zapata (Escenario 3)", "Tarea3_JuanZ_Escenario3"),
    "3": ("Tarea 2 - Marlon", "tarea2_Marlon"),
    "4": ("Tarea 3 - Marlon", "tarea3_Marlon"),
    "5": ("Tarea 2 - Brahian", "tarea2_brahian"),
    "6": ("Tarea 3 - Brahian", "tarea3_brahian"),
    "7": ("Tarea 2 - Michael", "Tarea2_Michael"),
    "8": ("Tarea 3 - Michael", "Tarea3_Michael"),
}


def ejecutar_modulo(nombre_modulo: str, cargados: set[str]) -> None:
    if nombre_modulo in cargados:
        modulo = importlib.import_module(nombre_modulo)
        modulo = importlib.reload(modulo)
    else:
        modulo = importlib.import_module(nombre_modulo)
        cargados.add(nombre_modulo)

    for nombre_func in ("consultar_registro", "main"):
        funcion = getattr(modulo, nombre_func, None)
        if callable(funcion):
            funcion()
            break


def main() -> None:
    cargados: set[str] = set()

    while True:
        print("\n=== SISTEMA CONSOLIDADO - GRUPO 19 ===")
        for clave, (descripcion, _) in MODULOS.items():
            print(f"{clave}. {descripcion}")
        print("0. Salir")

        opcion = input("Elige una opcion: ").strip()
        if opcion == "0":
            break

        if opcion in MODULOS:
            _, nombre_modulo = MODULOS[opcion]
            print(f"\n--- Ejecutando {nombre_modulo}.py ---")
            try:
                ejecutar_modulo(nombre_modulo, cargados)
            except Exception as exc:
                print(f"Error al ejecutar {nombre_modulo}: {exc}")
        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    main()