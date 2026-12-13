# Ejercicio 2: Contar números pares en un rango
# Descripción: Pide al usuario dos números enteros a y b (donde a < b). El programa debe contar cuántos números pares hay en el rango de a a b (incluidos).
# Objetivo: Practicar el uso de bucles y condicionales con if para identificar números pares.

a: int = int(input("Introduce un número positivo: "))
b: int = int(input("Introduce otro número positivo: "))

while a > b:
    b = int(input("Introduce otro número positivo: "))

numeros: list[int] = [i for i in range(a, b + 1) if i % 2 == 0]
print(len(numeros))
