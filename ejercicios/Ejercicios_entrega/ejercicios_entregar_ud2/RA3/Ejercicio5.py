# Ejercicio 5. Números perfectos hasta n
# Enunciado: Diseña un programa que muestre todos los números perfectos menores o iguales que n, donde n es un número entero positivo introducido por el usuario. 
# Un número perfecto es igual a la suma de sus divisores propios positivos, excluyendo al propio número. Por ejemplo, el 6 es perfecto porque 1 + 2 + 3 = 6.

# Requisitos

# Solicitar al usuario un número entero positivo n.
# Utilizar bucles para encontrar los divisores propios de cada número hasta n.
# Determinar si la suma de los divisores propios es igual al número analizado.
# Mostrar todos los números perfectos encontrados.
# Ayuda: Los únicos números perfectos menores que 1000 son 6, 28 y 496.

print("\033c", end="")

print("\n---------------- Ejercicio 5 ---------------")
print("-------------- Números perfectos ---------------\n")

suma: int = 0
lista: list[int] = []

while True:
    entrada = input("Introduce un número positivo para buscar números perfectos: ")
    try:
        numero = int(entrada)
        if numero > 0:
            break
    except ValueError:
        print("Por favor, introduce un valor numérico.")

for i in range(1, numero):
    suma = 0
    for j in range(1, i):
        if i % j == 0:
            suma += j  

    if i == suma:
        lista.append(i)  
print(f"Los números encontrados son: {lista}", end=" ")
print("\n")