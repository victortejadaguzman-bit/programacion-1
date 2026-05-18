import random

#1.Escribir un programa que almacene las asignaturas de un curso (por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista y la muestre por pantalla. Crear dos funciones, una para mostrar y otra para almacenar. Ejemplo de menú:
# a. Mostrar Asignaturas.
# b. Cargar Asignaturas.

#2.Escribir un programa que almacene las asignaturas de un curso (por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista y la muestre por pantalla el mensaje Yo estudio <asignatura>, donde <asignatura> es cada una de las asignaturas de la lista.

#3.Escribir un programa que almacene las asignaturas de un curso (por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista, pregunte al usuario la nota que ha sacado en cada asignatura y elimine de la lista las asignaturas aprobadas. Al final el programa debe mostrar por pantalla las asignaturas que el usuario tiene que repetir.

# def cargar_asignaturas():
#     asignaturas = []
#     bandera = True
#     while bandera:
#         pregunta = input("ingrese la asignatura que quiera ingreasar a la lista, para terminar presione fin: ")
#         if pregunta == "fin":
#             break
#         else:
#             asignaturas.append(pregunta)
#     return asignaturas

# def mostrar_asignaturas(lista):
#     return lista

# def recorrer_asignaturas(lista):
#     for asignatura in lista:
#         print(f"yo estudio {asignatura}")

# def cargar_repetidas(lista):
#     repetir = []
#     for asignatura in lista:
#         nota = input(f"que nota te sacaste en {asignatura}: ")
#         if asignatura < 4:
#             repetir.append(asignatura)
#     return repetir

# def mostrar_repetidas(lista):
#     for asignaturas in lista:
#         print(f"debe repetir {asignaturas}")

# def main():
#     lista = cargar_asignaturas


# Realizar un programa que inicialice una lista con 10 valores aleatorios (del 1 al 10) y posteriormente muestre en pantalla cada elemento de la lista junto con su cuadrado y su cubo.

# def inicializar_lista_numeros()->list:
#     lista = []
#     for i in range(0,10):
#         numero = random.randint(1,100)
#         lista.append(numero)
#     return lista

# def numero_elevado(lista):
#     for i in range(0,10):
#         print(lista[i], lista[i] ** 2, lista[i] ** 3)

# def main():
#     arr = inicializar_lista_numeros()
#     numero_elevado(arr)


# Crea una lista e inicializala con 5 cadenas de caracteres leídas por teclado. Copia los elementos de la lista en otra lista pero en orden inverso, y muestra sus elementos por la pantalla.

# def inicializar_lista_str()->list:
#     lista = []
#     for i in range(0,5):
#         cadena = input("ingrese una cadena: ")
#         lista.append(cadena)

#     return lista

# def lista_inversa(lista:list)->list:
#     arr = []
#     for i in range(len(lista)-1, -1, -1):
#         arr.append(lista[i])
    
#     return arr

# def main():
#     lista = inicializar_lista_str()
#     print(lista_inversa(lista))

# main()

# Se quiere realizar un programa que lea por teclado las 5 notas obtenidas por un alumno (comprendidas entre 0 y 10). A continuación debe mostrar todas las notas, la nota media, la nota más alta que ha sacado y la menor.

# def notas()->list:
#     lista = []
#     for i in range(0,5):
#         notas = int(input("escriba las notas: "))
#         lista.append(notas)
    
#     return lista

# def media(lista:list)->int:
#     total = 0
#     for i in lista:
#         total += i
    
#     return total / len(lista)

# def nota_alta(lista:list)->int:
#     numero_mayor = 0
#     for i in lista:
#         if numero_mayor < i:
#             numero_mayor = i
    
#     return numero_mayor

# def nota_baja(lista:list)->int:
#     numero_menor = lista[0]
#     for i in lista[1:5:1]:
#         if numero_menor > i:
#             numero_menor = i

#     return numero_menor

# def main():
#     lista = notas()
#     print(media(lista))
#     print(nota_alta(lista))
#     print(nota_baja(lista))

# main()

# Programa que declare una lista y la vaya llenando de números hasta que introduzcamos un número negativo. Entonces se debe imprimir el vector (sólo los elementos introducidos).

# def lista_positiva():
#     lista = []
#     bandera = True
#     while bandera:
#         numero = int(input("ingrese un numero positivo: "))
#         if numero > -1:
#             lista.append(numero)
#             print(lista)
#         else:
#             print("solo los elementos introducidos")
#             bandera = False
    
#     return lista
        
# Hacer un programa que inicialice una lista de números con valores aleatorios (10 valores), y posterior ordene los elementos de menor a mayor.

# def inicializar_lista_numeros()->list:
#     lista = []
#     for i in range(0,10):
#         numero = random.randint(1,100)
#         lista.append(numero)
#     return lista

# def ordenar_lista(lista)->list:
#     for i in range(len(lista)-1):
#         for j in range(len(lista)-1-i):
#             if lista[j] > lista[j+1]:
#                 num = lista[j+1]
#                 lista[j+1] = lista[j]
#                 lista[j] = num

#     return lista


# def main():
#     lista = inicializar_lista_numeros()
#     print(lista)
#     print(ordenar_lista(lista))


# Crea un programa que pida un número al usuario un número de mes (por ejemplo, el 4) y diga cuántos días tiene (por ejemplo, 30) y el nombre del mes. Debes usar listas. Para simplificarlo vamos a suponer que febrero tiene 28 días

def pedir_numero():
    numero = int(input("ingresar numero del mes 1/12: "))
    while numero > 12 or numero < 1:
        numero = int(input("ingresar numero del mes 1/12: "))

    return numero

def meses()->list:
    meses = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]
    return meses

def dias()->list:
    dias = [31,28,31,30,31,30,31,31,30,31,30,31]
    return dias

def main():
    numero = pedir_numero() -1
    mes = meses()
    dia = dias()
    print(f"mes: {mes[numero]}, dia: {dia[numero]}")

    

main()