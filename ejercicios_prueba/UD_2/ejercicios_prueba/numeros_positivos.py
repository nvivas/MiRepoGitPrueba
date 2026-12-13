# Ejercicio 3: Suma de números positivos
# Descripción: Escribe un programa que pida al usuario números enteros hasta que introduzca 0. 
# Al final, el programa debe mostrar la suma de todos los números positivos introducidos.
# Objetivo: Utilizar un bucle while para mantener la entrada de números y condicionales if para acumular solo los positivos.

numero: int = 1
suma: int = 0
while numero != 0:
    numero = int(input("Introduce un número positivo: "))
    suma += numero

print(f"La suma de todos los números es: {suma}")
