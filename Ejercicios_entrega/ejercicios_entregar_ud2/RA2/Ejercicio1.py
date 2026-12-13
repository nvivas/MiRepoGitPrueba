# Ejercicio 1. Cálculo del valor máximo de cinco números
# Enunciado: Diseña un programa que calcule el valor máximo de cinco números enteros introducidos por el usuario/a. 
# Utiliza una estrategia basada en mantener un «candidato a valor máximo» que se actualiza cuando se encuentra un número mayor.

# Requisitos

# Solicitar al usuario cinco números enteros, uno a uno.
# Utilizar una variable para almacenar el mayor valor encontrado hasta el momento.
# Comparar cada número con el candidato a máximo y actualizarlo si es necesario.
# Mostrar el número máximo al finalizar.
# Resolverlo mediante sentencias condicionales, sin utilizar bucles for ni while.
print("\033c", end="")
print("\n---------------- Ejercicio 1 ---------------")
print("--------- Cálculo del valor máximo de cinco números ---------------\n")

mayor: int = 0

num1: int = int(input("Introduce el primer número: "))
mayor = num1

num2: int = int(input("Introduce el segundo número: "))
if num2 > mayor:
    mayor = num2

num3: int = int(input("Introduce el tercero número: "))
if num3 > mayor:
    mayor = num3

num4: int = int(input("Introduce el cuarto número: "))
if num4 > mayor:
    mayor = num4

num5: int = int(input("Introduce el quinto número: "))
if num5 > mayor:
    mayor = num5

print(f"El número mayor es: {mayor}")
print("\n")

