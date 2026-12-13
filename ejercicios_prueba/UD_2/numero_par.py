# Ejercicio 5: Determinar si un Número es Par o Impar
# Enunciado: Escribe un programa que solicite al usuario un número entero y determine si es par o impar. 
# Recuerda que un número es par si es divisible por 2 sin dejar resto.

numero: int = int(input("Introduce un número: "))

if numero == 0:
    print(f"El número {numero} es neutro")
elif numero % 2 == 0:
    print(f"El número {numero} es par")
else:
    print(f"El número {numero} es impar")