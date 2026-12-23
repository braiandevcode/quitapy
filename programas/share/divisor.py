# MODULO PARA CREAR GUIONES DE SEPARACION
def crear_divisor_terminal(separator:str) -> None:
    divisor_terminal: str=""
    for _ in range(1, 120):
        divisor_terminal+= separator

    print(f"{divisor_terminal}\n")