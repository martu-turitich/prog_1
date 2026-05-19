#lista_numeros = list(range(10, 20, 2))
#print(lista_numeros)


def calcular_factorial(numero):
    if numero == 0:
        resultado = 1
    else:
        resultado = numero * calcular_factorial(numero - 1)
#                            intenta resolver esto: que seria 
#                            el factorial del número anterior
#                            como llama a la función, se 
#                            repite. 
    return resultado

print(calcular_factorial(5))
"""
def calcular_factorial(numero):
    if numero == 0:
        resultado = 1
    else:
        resultado = numero * calcular_factorial(numero - 1)
"""
# en ningun momento se cumple el IF, hasta que conseguimos el factorial de 0
# una vez tengamos ese resultado, completamos los anteriores ya que conseguimos
# cuanto valia cada factorial: 1!x2!=2 - 2!x3!=6 - 3!x4!=24 y llegamos al 4!x5!=120




