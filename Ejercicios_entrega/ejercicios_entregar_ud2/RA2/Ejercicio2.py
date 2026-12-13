# Ejercicio 2. Cálculo del número más cercano
# Enunciado: Diseña un programa que, dados cinco números enteros, determine cuál de los cuatro últimos es el más cercano al primero.

# Requisitos

# Solicitar al usuario cinco números enteros.
# Calcular la diferencia absoluta entre el primer número y cada uno de los otros cuatro.
# Determinar cuál de las diferencias es la menor y mostrar el número correspondiente.
# Resolverlo mediante sentencias condicionales, sin utilizar bucles for ni while.

print("\033c", end="")
print("\n---------------- Ejercicio 2 ---------------")
print("--------- Cálculo del número más cercano ---------------\n")

menor: int = 0
resta: int = 0
numero: int = 0

num1: int = int(input("Introduce el primer número: "))

num2: int = int(input("Introduce el segundo número: "))
resta = abs(num1 - num2)
menor = resta
numero = num2

num3: int = int(input("Introduce el tercero número: "))
resta = abs(num1 - num3)
if menor > resta:
    menor = resta
    numero = num3

num4: int = int(input("Introduce el cuarto número: "))
resta = abs(num1 - num4)
if menor > resta:
    menor = resta
    numero = num4

num5: int = int(input("Introduce el quinto número: "))
resta = abs(num1 - num5)
if menor > resta:
    menor = resta
    numero = num5

print(f"La menor diferencia con el primer número es la del número: {numero}")
print("\n")