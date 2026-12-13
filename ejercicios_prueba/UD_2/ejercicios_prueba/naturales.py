# Ejercicio 1: Imprimir los primeros N números naturales
# Descripción: Escribe un programa que solicite al usuario un número entero N y que imprima los números naturales desde 1 hasta N.
# Objetivo: Trabajar con bucles for y while.

numero: int = 0
while numero <= 0:
    numero = int(input("Introduce un número positivo: "))

for i in range(1, numero + 1):
    print(i, end= " ")
