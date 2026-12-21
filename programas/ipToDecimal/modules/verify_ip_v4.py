from dataclasses import dataclass

@dataclass
class ResultadoValidacion:
    tipo: str
    msg: str
    es_valido: bool
    ip: str


def verificar_ipv4(ip: str) -> ResultadoValidacion:
    lista_puntos: list[str] = []
    lista_octetos_ip: list[str] = []
    octeto: str = ""
    es_valido: bool = False

    for i, caracter in enumerate(ip):

        if caracter == ".":
            lista_puntos.append(caracter)
            octeto = ""
            continue

        if not caracter.isnumeric():
            return ResultadoValidacion(
                tipo="OCTETO_NO_NUMERICO",
                msg="Los octetos de la IP deben ser numericos",
                es_valido=es_valido,
                ip=""
            )

        if i + 1 < len(ip) and ip[i + 1] == ".":
            octeto += caracter
            lista_octetos_ip.append(octeto)

        elif i + 1 == len(ip):
            octeto += caracter
            lista_octetos_ip.append(octeto)

        else:
            octeto += caracter

        num_octeto: int = int(octeto)

        if num_octeto > 256:
            return ResultadoValidacion(
                tipo="OCTETO_INVALIDO",
                msg="El tamaño decimal de uno de los octetos no es válido",
                es_valido=False,
                ip=""
            )

    if len(lista_octetos_ip) != 4 or len(lista_puntos) != 3:
        return ResultadoValidacion(
            tipo="IP_INVALIDO",
            msg="La dirección IPv4 proporcionada no es válida",
            es_valido=False,
            ip=""
        )

    return ResultadoValidacion(
        tipo="VALIDACION_EXITOSA",
        msg="La dirección IPv4 es válida",
        es_valido=True,
        ip=".".join(lista_octetos_ip)
    )