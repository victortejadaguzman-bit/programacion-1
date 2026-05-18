from arrays import inicializar_lista_numeros

# Se desea eliminar todos los números duplicados de una lista o vector (array). Por ejemplo, si el array toma los valores: 4 7 11 4 9 5 11 7 3 5 ha de cambiarse a 4 7 11 9 5 3 Escribir una función que elimine los elementos duplicados de un array

# lista = inicializar_lista_numeros()

# def eliminar_duplicados(lista:list)->list:
#     for i in range(len(lista)-1, -1, -1):
#         for j in range(i -1, -1, -1):
#             if lista[i] == lista[j]:
#                 lista.remove(lista[j])
#                 break

#     return lista

# def main():
#     print(eliminar_duplicados([4, 7, 11, 4, 9, 5, 11, 7, 3, 5]))

# Dada la siguiente lista: 34, 92, 100, 59, 87, 90, 1. Ordenar en orden descendente.

def listar_descendente(lista:list)->list:
    for i in range(len(lista)-1):
        for j in range(len(lista)-1):
            if lista[j] < lista[j+1]:
                num = lista[j]
                lista[j] = lista[j+1]
                lista[j+1] = num

    return lista

# Buscar el valor de la lista anterior e indicar su posición. Eliminar el valor más grande.

def indice_mayor(lista:list)->int:
    num_mas_grande = 0
    indice = 0
    for i in range(len(lista)):
        if num_mas_grande < lista[i]:
            num_mas_grande = lista[i]
            indice = i

    return indice

def eliminar_indice(lista:list,numero:int)->list:
    for i in range(len(lista)):
        if numero == i:
            lista.remove(lista[i]) 
            break

    return lista

def main():
    lista = listar_descendente([34, 92, 100, 59, 87, 90, 1])
    indice = buscar_mayor(lista)
    print(eliminar_indice(lista, indice))

main()