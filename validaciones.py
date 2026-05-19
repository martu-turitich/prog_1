import inputs

# region validaciones 

def validar_str_a_int (cadena: str) -> bool:
    if type (cadena) == str:
        validado = True
        for caracter in cadena:
            validado_actual = False
            for caracter_valido in "0123456789":
                if caracter == caracter_valido:
                    validado_actual = True
                    break
            
            if validado_actual == False:
                validado = False
                print(f"{caracter} fallo la validacion")
                break
    else: 
        validado = False
    return validado


def validar_str_a_float (cadena: str) -> bool:
    if type (cadena) == str:
        validado = True
        contador_punto = 0
        for caracter in cadena:
            validado_actual = False

            if caracter == ".":
                contador_punto += 1
                if contador_punto >= 2:
                    validado = False
                    break

            for caracter_valido in "0123456789":
                if caracter == caracter_valido:















