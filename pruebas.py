nombres = ["pedro","victor","nahuel","carlos"]
edades = [27, 23, 21, 34]
dni = [44256666,47902123,45909123,41345980]

for i in range(len(edades)-1):
    for j in range(len(edades)-1):
        if edades[j] > edades[j+1]:
            edades[j], edades[j+1] = edades[j+1], edades[j]
            nombres[j], nombres[j+1] = nombres[j+1], nombres[j]
        
menor = edades[0]
indice = 0
for i in range(len(edades)-1):
    if edades[i+1] < menor:
        menor = edades[i+1]
        indice = i+2

print(f"la persona menor es: \nnombre: {nombres[indice]} \nedad: {edades[indice]}, \ndocumento: {dni[indice]}")
