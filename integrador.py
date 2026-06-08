# Ejercicio integrador: Sistema de
# Biblioteca
# Contexto
# La biblioteca de la universidad necesita un pequeño sistema de consola para administrar
# sus libros.
# El programa debe permitir cargar libros, mostrarlos, buscarlos, prestar libros y devolverlos.
# El objetivo es integrar:
# Variables y tipos de datos
# Condicionales
# Ciclos repetitivos
# Listas
# Algoritmos básicos de búsqueda
# Menú de consola
# Resolución de problemas en Python
# Buenas prácticas para probar el programa
# Consigna
# Desarrollar un programa en Python que permita gestionar una biblioteca.
# Cada libro debe tener la siguiente información:
# titulo
# autor
# anio
# cantidad_disponible
# El sistema debe mostrar un menú con las siguientes opciones:
# 1. Agregar libro
# 2. Mostrar todos los libros
# 3. Buscar libro por título
# 4. Prestar libro
# 5. Devolver libro
# 6. Mostrar libros sin stock
# 7. Salir
# Reglas del sistema
# 1. No se puede prestar un libro si no hay ejemplares disponibles.
# 2. Al prestar un libro, la cantidad disponible disminuye en 1.
# 3. Al devolver un libro, la cantidad disponible aumenta en 1.
# 4. La búsqueda debe hacerse por título.
# 5. El programa debe funcionar hasta que el usuario elija salir.
# 6. Se deben validar opciones incorrectas del menú

titulos = []
autores = []
fechas = []
stock = []

def verificar_titulo(list_titulo, nombre_titulo):
    repetido = False
    if len(list_titulo) > 0: 
        for nombre in list_titulo:
            if nombre == nombre_titulo:
                repetido = True
                break
    else:
        print("la lista no contiene titulos aun.")

    return repetido


def agregar_libro(titulos:list,autores:list,fechas:list,stock:list):
    bandera = True
    while bandera == True:
        preguntar = input("desea ingresar un libro s/n: ").lower()
        if preguntar == "n":
            bandera = False
        elif preguntar == "s":
            nombre = input("ingresa el titulo: ")
            if verificar_titulo(titulos, nombre) == False:
                titulos.append(nombre)
                autor = input("ingresa el autor: ")
                autores.append(autor)
                año = int(input("ingresa el año de estreno: "))
                while año < 0:
                    año = int(input("ingresa el año de estreno: "))
                fechas.append(año)
                cantidad = int(input("ingresar cantidad disponible: ")) 
                while cantidad < 1:
                    cantidad = int(input("ingresar cantidad disponible: "))
                stock.append(cantidad)
                          
            else:
                print("ese libro ya se encuenta en la biblioteca")
        else:
            print("opcion no valida")

def mostrar_datos(titulos,autores,fechas,stock):
    print(f"autores: {titulos} \nautores: {autores} \nfechas: {fechas} \ndisponibles: {stock}")

def buscar_titulo(titulos,autores, fechas, stock):
    if len(titulos) > 0:
        nombre = input("ingrese el nombre del libro que busca: ")
        index = 0
        encontrado = False
        for i in range(len(titulos)):
            if titulos[i] == nombre:
                index = i
                encontrado = True
                break
        if encontrado == False:
            print("no se encontro el nombre del libro.")
        else:
            print(f"titulo: {titulos[index]} \nautor: {autores[index]} \nfechas: {fechas[index]} \ncantidad: {stock[index]}")
    else:
        print("aun no hay libros")

def prestar_libro(titulos,stock):
    if len(titulos) > 0: 
        encontrado = False
        libro = input("ingresar libro: ")
        index = 0
        for i in range(len(titulos)):
            if libro == titulos[i]:
                index = i
                encontrado = True
                break

        if encontrado == True:
            if stock[index] > 0:
                stock[index] -= 1
                print("libro prestado con exito")
            else:
                print("no hay stock del libro")
        else:
            print("no se encontro el libro que desea")
    else:
        print("no hay libros para prestar")

def devolver_libro(titulos,stock):
    if len(titulos) > 0:
        libro = input("ingresar el libro que va a devovler: ")
        for i in range(len(titulos)):
            if libro == titulos[i]:
                stock[i] =+1
    else:
        print("la biblioteca esta vacia.")

def libros_sin_stock(titulos,stock,fechas,autores):
    if len(titulos) > 0:
        for i in range(len(stock)):
            if stock[i] == 0:
                print(f"stock: {stock[i]} \ntitulo: {titulos[i]} \nfechas: {fechas[i]} \nautor: {autores[i]}")
                print("")
    else:
        print("aun no hay libros")
        

def main():
    bandera = True
    while bandera == True:
        print("Menu de opciones")
        print("1. agregar libro")
        print("2. amostrar biblioteca")
        print("3. buscar por titulo")
        print("4. prestar libro")
        print("5. agregar libro")
        print("6. agregar libro")
        print("7. salir")

        opcion = int(input("ingrese una opcion: "))
        match opcion:
            case 1:
                agregar_libro(titulos,autores,fechas,stock)
            case 2:
                mostrar_datos(titulos,autores,fechas,stock)
            case 3:
                buscar_titulo(titulos,autores,fechas,stock)
            case 4:
                prestar_libro(titulos,stock)
            case 5:
                devolver_libro()
            case 7:
                print("ha salido del sistema.")
                bandera = False
            case _:
                print("ingrese una de las opciones dadas.")