# Ejercicio 3. Identificación del número más alejado
# Enunciado: Diseña un programa que, dados cinco números enteros introducidos por el usuario, 
# determine cuál de los cuatro últimos números es el más alejado del primero.

# Requisitos

# Solicitar al usuario cinco números enteros.
# Calcular la diferencia absoluta entre el primer número y cada uno de los otros cuatro.
# Identificar cuál de las cuatro diferencias es la mayor.
# Mostrar el número más alejado del primero y la diferencia absoluta correspondiente.
# Resolverlo mediante sentencias condicionales, sin utilizar bucles for ni while.

print("\033c", end="")
print("\n---------------- Ejercicio 3 ---------------")
print("--------- Identificación del número más alejado ---------------\n")

mayor: int = 0
resta: int = 0
numero: int = 0

num1: int = int(input("Introduce el primer número: "))
num2: int = int(input("Introduce el segundo número: "))
resta = abs(num1 - num2)
mayor = resta
numero = num2

num3: int = int(input("Introduce el tercero número: "))
resta = abs(num1 - num3)
if mayor < resta:
    mayor = resta
    numero = num3

num4: int = int(input("Introduce el cuarto número: "))
resta = abs(num1 - num4)
if mayor < resta:
    mayor = resta
    numero = num4

num5: int = int(input("Introduce el quinto número: "))
resta = abs(num1 - num5)
if mayor < resta:
    mayor = resta
    numero = num5

print(f"\nEl número más alejado es: {numero}")
print(f"La diferencia absoluta es: {mayor}")
print("\n")