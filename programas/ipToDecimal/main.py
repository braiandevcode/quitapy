from .modules.ip_to_decimal import cambiarIpADecimal

def main():
    print("------- DIRECCION IPv4 A DECIMAL ------")

    ip = input("Ingresa una dirección IPv4: ")

    print(cambiarIpADecimal(ip))

    print("---------------------------------------\n")


if __name__ == "__main__":
    main()