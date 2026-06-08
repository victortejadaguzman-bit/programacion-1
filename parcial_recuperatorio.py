producto = []
stock = []
precio = []
codigo = []

def validar_codigo(dato,lista):
    valor = "no repetido"
    for cod in lista:
        if cod == dato:
            valor = "repetido"
            break

    return valor

def carar_producto(producto,stock,precio,codigo):
    while True:
        pregunta = input("desea ingresar productos (s/n): ").lower()
        if pregunta == "n":
            break
        elif pregunta == "s":
            ingresar_codigo = int(input("ingresar codigo: "))
            if validar_codigo(ingresar_codigo,codigo) != "repetido":
                codigo.append(ingresar_codigo)
                ingresar_nombre = input("ingrese el nombre del producto: ")
                producto.append(ingresar_nombre)
                ingresar_precio = int(input("ingresar precio: "))
                while ingresar_precio < 1:
                    ingresar_precio = int(input("ingresar precio: "))
                precio.append(ingresar_precio)
                ingresar_stock = int(input("ingresar stock disponible: "))
                while ingresar_stock < 0:
                    ingresar_stock = int(input("ingresar stock disponible: "))
                stock.append(ingresar_stock)
        else:
            print("\nel dato ingresado no corresponde a las opciones.")

def mostrar_productos(producto,stock,precio,codigo):
    for i in range(len(producto)):
        print(f"\nproducto: {producto[i]} \nstock: {stock[i]} \nprecio: {precio[i]} \ncodigo: {codigo[i]}")
        print("")

def buscar_por_codigo(producto,stock,precio,codigo):
    if len(codigo) > 0:
        pregunta = int(input("que codigo desea buscar: "))
        encontrado = False

        for i in range(len(codigo)):
            if codigo[i] == pregunta:
                print("\nse encontro el codigo")
                print(f"\ncodigo: {codigo[i]} \nnombres: {producto[i]} \nprecios: {precio[i]} \nstocks: {stock[i]}")
                encontrado = True
                break
        if encontrado == False:
            print("\nno se encontro el codigo ingresado")
    else:
        print("\ntodavia no hay ningun producto")

def ordenar_por_precio(producto,stock,precio,codigo):
    if len(precio) > 0:
        for i in range(len(precio)):
            for j in range(len(precio)-1):
                if precio[j] > precio[j+1]:
                    precio[j+1], precio[j] = precio[j], precio[j+1]
                    producto[j+1], producto[j] = producto[j], producto[j+1]
                    stock[j+1], stock[j] = stock[j], stock[j+1]
                    codigo[j+1], codigo[j] = codigo[j], codigo[j+1]

        print(f"\nproductos: {producto} \nstock: {stock} \nprecios: {precio}, \ncodigos:{codigo}")
                    
    else:
        print("\nno hay productos")
                
            
def menor_stock(producto,stock,precio,codigo):
    if len(stock) > 0:
        menor = stock[0]
        index = 0
        for i in range(len(stock)):
            if stock[i] < menor:
                menor = stock[i]
                index = i
        
        print(f"\nproducto: {producto[index]} \nstock: {stock[index]} \nprecio: {precio[index]} \ncodigo: {codigo[index]}")
    
    else:
        print("\naun no hay productos")

def total_inventario(stock,precio):
    if len(stock) > 0:
        total = 0
        for i in range(len(precio)):
            total += precio[i] * stock[i]

        print(f"\nvalor total del inventario: {total}")

    else:
        print("\naun no hay productos") 


def main():
    continuar = True

    while continuar:
        print("\n-- Menu de opciones --\n")
        print("1.cargar productos")
        print("2.mostrar productos")
        print("3.buscar por codigo")
        print("4.ordenar por precio")
        print("5.producto con menor stock")
        print("6.total del inventario")
        print("7.salir")
        
        opcion = int(input("ingrese una opcion(1-7): "))
        match opcion:
            case 1:
                carar_producto(producto,stock,precio,codigo)
            case 2:
                mostrar_productos(producto,stock,precio,codigo)
            case 3:
                buscar_por_codigo(producto,stock,precio,codigo)
            case 5:
                menor_stock(producto,stock,precio,codigo)
            case 6:
                total_inventario(stock,precio)
            case 7:
                break
            case _:
                print("opcion no valida.")


main()