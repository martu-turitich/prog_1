"""
modulo que contiene las funcions de entrada
y vaidaciones de datos :p

"""
# region inputs

def pedir_entero (mensaje: str, mensaje_error: str = "ERROR, ingrese un numero valido", minimo: int = False, maximo: int = False, reintentos = 5) -> int:
    numero_ingresado = int(input(mensaje))

    while (minimo != False and numero_ingresado < minimo) or (maximo != False and numero_ingresado > maximo):
        if reintentos < 0:
            numero_ingresado = None
            break
        numero_ingresado = int(input(mensaje_error))
        reintentos -= 1
    return numero_ingresado

# end region inputs


# region validaciones



# end region








