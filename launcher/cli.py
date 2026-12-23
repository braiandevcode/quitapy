from importlib import import_module

PROGRAMAS = {
    "1": {
        "nombre": "ipv4ToDecimal",
        "modulo": "programas.ipToDecimal.main"
    },
    "2": {
        "nombre": "divisibilidadYresto",
        "modulo": "programas.divisibilidadYresto.main"
    }
}


def main():

    while True:

        print("\n=================================")
        print("       MIS PROGRAMAS - PYTHON")
        print("=================================")

        print("\nSelecciona un programa:\n")

        for opcion, programa in PROGRAMAS.items():
            print(f"[{opcion}] {programa['nombre']}")

        print("\n[0] Salir")

        seleccion = input("\nOpción: ").strip()

        if seleccion == "0":
            print("Hasta pronto.")
            break

        if seleccion not in PROGRAMAS:
            print("Opción no válida.")
            continue

        programa = PROGRAMAS[seleccion]

        print(f"\nIniciando {programa['nombre']}...\n")

        modulo = import_module(programa["modulo"])

        modulo.main()


if __name__ == "__main__":
    main()