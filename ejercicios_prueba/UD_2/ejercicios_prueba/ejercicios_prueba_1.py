# Listas de nombres y edades
nombres: list[str] = ["Ana", "Carlos", "Juan"]
edades: list[int] = [28, 34, 25]

# Usamos zip() para combinar y recorrer las listas con un bucle for
for nombre, edad in zip(nombres, edades):
    print(f"{nombre} tiene {edad} años.")


nombres: list[str] = ["Ana", "Carlos", "Juan"]

# Usamos enumerate para obtener el índice y el valor
for indice, nombre in enumerate(nombres):
    print(f"El índice {indice} corresponde a {nombre}.")
  


# Lista inicial de nombres
nombres: list[str] = ["Ana", "Carlos", "Juan"]

# Crear una lista de tuplas (índice, nombre) usando list() y enumerate()
nombres_enumerados: list[tuple] = list(enumerate(nombres))
print(nombres_enumerados)
# Salida: [(0, 'Ana'), (1, 'Carlos'), (2, 'Juan')]

# Recorrer la lista de tuplas e imprimir cada nombre con su posición
for i, nombre in nombres_enumerados:
    print(f"El nombre {nombre} está en la posición {i}")

# Descomponer la lista de tuplas nombres_enumerados usando zip()
a, b = zip(*nombres_enumerados)
print(a) # Salida: (0, 1, 2)
print(b) # Salida: ('Ana', 'Carlos', 'Juan')

# Crear una lista de cuadrados de números del 1 al 5
cuadrados: list[int] = [x**2 for x in range(1, 6)]
print(cuadrados) # Salida: [1, 4, 9, 16, 25]

# Crear una lista de números del 1 al 10 que solo incluya los pares
numeros: list[int] = [i for i in range(1, 11) if i % 2 == 0]
print(numeros) # Salida: [2, 4, 6, 8, 10]



  