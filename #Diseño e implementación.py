# Diseño e implementación

def pares(arreglo, n):
    for i in range(n):
        for j in range(n):
            print(str(arreglo[i]) + "-" + str(arreglo[j]))


# Entrada de la matriz/vector
n = int(input("Ingrese el tamaño del arreglo: "))

lista = [] # Lista a usar para operar

for i in range(n):
    numero = int(input("Ingrese un numero entero: "))
    lista.append(numero)

pares(lista, n)

# Explicación
"""
Se manejo una entrada dinamica de datos, los datos se llenan con una lista y un append para de esa forma tener el arreglo (lista)
con todos los valores para posteriormente, mediante el uso de la funcion pares. Crear todos los pares posibles con los valores
que se hayan introducido (OJO, solo valores enteros).

¿Como maneja O(n^2)?
Lo maneja ya que se tienen dos ciclos FOR los cuales cada una dan O(n). O(n) * O(n) = O(n^2)
El primer ciclo For maneja "n" numero de veces, y el segundo ciclo For manejan "n" numero de veces

"""



















