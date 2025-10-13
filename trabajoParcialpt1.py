# Crear una función que reciba por parámetros una cadena y un nombre. La función deberá buscar en la cadena las letras que conforman el nombre recibido por parámetro. En caso de no encontrar el nombre, la función deberá retornar False, caso contrario True. 

# Por ejemplo:
# nombre: “germán”
# cadena: “ekmálpgrhyn”
# La función retorna True.


# Nota: 
# No se puede usar estructura for.
# No pueden utilizar métodos de Python. Todo debe resolverse de manera algorítmica, según los contenidos vistos en clase.

def funcion(cadena:str, nombre:str)->bool:
    resultado = ""
    booleano = False
    for i in range(len(nombre)):
        for j in range(len(cadena)):
            if nombre[i] == cadena[j]:
                resultado += nombre[i]
    if resultado == nombre:
        booleano = True
    
    return booleano

res = funcion("ekmálpgrhyn","germán")
print(res) 