def validate_number(numero, minimo, maximo)-> int|None:
    if numero >= minimo and numero <= maximo:
        return numero
    
def validate_string(cadena, length:int)-> str|None:
    if len(cadena) == length:
        return str

