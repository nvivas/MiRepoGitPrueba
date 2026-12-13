# Ejercicio 1. Suma de números impares
# Enunciado: Escribe un programa que solicite al usuario un número entero n y calcule la suma de todos los números impares entre 1 y n.

# Requisitos

# Solicitar al usuario un número entero n.
# Utilizar un bucle para recorrer los números y acumular la suma de los impares.
# Mostrar el resultado de la suma.

print("\033c", end="")

print("\n---------------- Ejercicio 1 ---------------")
print("---------------- Suma impares ---------------\n")

suma: int = 0
while True:
    
    try:
        numero: int = int(input(f"Introduce un número entero: "))
        if numero > 0:
            break
        else:
            print("El número tiene que ser mayor que 0")
    except ValueError:
        print("Por favor, introduce un valor numérico.")
for i in range(1, numero + 1):
    if i % 2 == 1:
        suma += i

print(f"La suma de los impares hasta el número {numero} es: {suma}")
print("\n")