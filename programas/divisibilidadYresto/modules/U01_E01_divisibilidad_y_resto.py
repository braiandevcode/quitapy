# DIVISIBILIDAD Y RESTO
from dataclasses import dataclass
from programas.share.divisor import crear_divisor_terminal

# CONFIGURO DATACLASS
@dataclass
class CocienteYResto:
   numero:int
   divisor:int
   cociente:int 
   resto: int

# INICIA LOOP
def iniciarLoop() -> CocienteYResto:
   cociente_entero: int=0
   resto_n: int = 0
   # AQUI EMPIEZA A PREGUNTAR
   while True :     
      # PEDIR AMBOS NUMEROS
      crear_divisor_terminal("-") 
      numero=input("Ingrese un numero: ")
      crear_divisor_terminal("-") 

      # MIENTRAS EL VALOR DE numero NO SEA NUMERICO
      while not numero.isnumeric():
         crear_divisor_terminal("-") 
         print("Ingrese un valor numerico\n")
         crear_divisor_terminal("-") 
         # VOLVER A PEDIR
         numero=input("Ingrese un numero: ")
         crear_divisor_terminal("-") 
      
      crear_divisor_terminal("-") 
      divisor=input("Ingrese el divisor: ")
      crear_divisor_terminal("-") 
      # MIENTRAS EL VALOR DE divisor NO SEA NUMERICO O EL DIVISOR SEA CERO
      while not divisor.isnumeric() or int(divisor) == 0:
         crear_divisor_terminal("-") 
         print("Ingrese un divisor numerico distinto de cero.\n")
         crear_divisor_terminal("-") 
         # VOLVER A PEDIR
         divisor=input("Ingrese el divisor: ")
         crear_divisor_terminal("-") 

      # CONVIERTO A VALORES NUMERICOS
      numero_a_int: int = int(numero)
      divisor_a_int: int = int(divisor)
   
      cociente_entero= numero_a_int // divisor_a_int         
      resto_n= numero_a_int % divisor_a_int

      #RETORNO
      return CocienteYResto(
         numero=numero_a_int,
         divisor=divisor_a_int,
         cociente=cociente_entero,
         resto=resto_n
      )
         
# FUNCION QUE VERIFICA SI ES DIVISIBLE O NO
def verificarDivisible(resto:int) -> None:
   # PREGUNTO SI EL RESTO DEVUELVE CERO O NO
   if resto == 0:
      print("El numero es divisible\n") # El resto es cero, cociente entero
      crear_divisor_terminal("-") 
   else:
      print("El numero no es divisible\n") # el resto tiene sobrantes, cociente con decimales
      crear_divisor_terminal("-") 

# FUNCION PARA SIMPLEMENTE IMPRIMIR VALORES
def imprimirVariables(resultado: CocienteYResto) -> None: 
   crear_divisor_terminal("-")  
   print(f"Cociente: {resultado.cociente}\n")
   crear_divisor_terminal("-") 
   print(f"Resto: {resultado.resto}\n")
   crear_divisor_terminal("-") 
   verificarDivisible(resultado.resto)

def comprobarOperacionMatematica(resultado: CocienteYResto)-> None:
   print(f"{resultado.numero}= {resultado.divisor} x {resultado.cociente} + {resultado.resto}\n")

def init():
   resultado: CocienteYResto = iniciarLoop()
   imprimirVariables(resultado)
   crear_divisor_terminal("-")
   comprobarOperacionMatematica(resultado)
   crear_divisor_terminal("-")

