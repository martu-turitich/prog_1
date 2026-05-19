'''
# Realizar una función recursiva que calcule 
# la suma de los primeros números naturales:
def sumar_naturales(numero: int) -> int:
    if numero == 0:
        return 0
    else:
        return numero + sumar_naturales(numero - 1)
print (sumar_naturales(5))


# Realizar una función recursiva que calcule la
# potencia de un número:
def calcular_potencia (base: int, exponente: int)-> int:
    if exponente == 0:
        return 1
    else: 
        return base * calcular_potencia(base, exponente - 1)
print (calcular_potencia(2, 3))


# Realizar una función recursiva que permita 
# realizar la suma de los dígitos de un número:
def sumar_digitos (numero: int) -> int:
    if numero == 0:
        return 0
    else:
        return (numero % 10) + sumar_digitos(numero // 10)
print (sumar_digitos(1234))
'''

'''
# Realizar una función para calcular el número 
# de Fibonacci de un número ingresado por 
# consola. La función deberá seguir el siguiente
# prototipo:
def calcular_fibonacci (numero: int) -> int:
'''


print("▉")


