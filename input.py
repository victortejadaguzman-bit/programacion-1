from validate import * 

def get_int(mensaje:str, mensaje_error:str, minimo:int, maximo:int, reintentos:int)-> int|None:
    resultado = 0
    bandera = True
    while reintentos > 0 and bandera == True:
        numero = int(input("Ingrese un numero entre 1 a 10, (solo tendra 3 intentos): "))
        if validate_number(numero, minimo, maximo):
            resultado = numero
            bandera = False
        else:
            print(mensaje_error)
            reintentos -= 1
    if reintentos == 0:
        resultado = None
    return f"Este fue el numero ingresado: {resultado}"
    
devolver_numero = get_int("Se le pedira un numero", "El dato ingresado no es valido", 1, 10, 3)
print(f"el resultado fue: {5}")

def get_string(longitud:int)-> str|None:
    cadena = input("Ingrese una palabra que contenga 5 caracteres: ")
    if validate_string(cadena, longitud):
        resultado = cadena
    else:
        resultado = None

    return resultado

devolver_str = get_string(5)
print(f"el resultado fue: {get_string}")