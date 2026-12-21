from programas.ipToDecimal.modules.verify_ip_v4 import verificar_ipv4

def invertirSigno(num:int) -> int:
    # PREGUNTO SI EL INDICE ES MENOR A 0, E SER ASI INVIERTO EL SIGNO A POSITIVO
    if num < 0:
        num = num * -1

    return num

def invertirIndices(start:int, stop:int)-> list[int]:
    lista_indices_invertidos:list[int] = []
    for i in range(start, stop):
        # ASEGURO QUE EL VALOR SEA POSITIVO
       lista_indices_invertidos.append(invertirSigno(i))

    return lista_indices_invertidos

def cambiarIpADecimal(ip:str) -> int:
    OCTETO: int = 256
    resultado:int=0
    verificar = verificar_ipv4(ip)
    if verificar.es_valido == True and verificar.tipo == "VALIDACION_EXITOSA":
        # INVIERTO INDICES
        lista_indice_invertido = invertirIndices(-3, 1)
        # RECORRO CADA INDICE Y SU VALOR LA LISTA CON enumerate
        for indice, octeto in enumerate(verificar.ip.split('.')):
            resultado += int(octeto) * (OCTETO ** lista_indice_invertido[indice])

        return resultado
    else:
       raise Exception(verificar.msg)
       