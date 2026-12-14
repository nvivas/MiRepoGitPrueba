# Ejercicio 2. Números primos hasta n
# Enunciado: Diseña un programa que indique todos los números primos hasta un número n introducido por el usuario.

# Requisitos

# Solicitar al usuario un número entero positivo.
# Utilizar bucles para determinar si un número es primo.
# Mostrar los números primos encontrados.

print("\033c", end="")

print("\n---------------- Ejercicio 2 ---------------")
print("-------------- Números primos ---------------\n")

# numero: int = 0
primo: bool = True
lista: list[int] = []

while True:
    try:
        numero: int = int(input("Introduce un número entero positivo: "))
        if numero > 0:
            break
        else:
            print("El número tiene que ser mayor que 0")
    except ValueError:
        print("Por favor, introduce un valor numérico.")

while numero <= 0:
    numero = int(input("Introduce un número entero positivo: "))

for i in range(2, numero + 1):
    primo = True
    for j in range(2, i):
        if i % j == 0:
            primo = False
            break
    if primo:
        lista.append(i)

print(f"\nLos números primos hasta el número {numero} son:")
print(lista)
print("\n")