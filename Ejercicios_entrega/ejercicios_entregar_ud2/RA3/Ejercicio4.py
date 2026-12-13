# Ejercicio 4. Contador de números positivos, negativos y ceros
# Enunciado: Diseña un programa que permita al usuario introducir n números enteros y cuente cuántos de ellos son positivos, 
# cuántos son negativos y cuántos son ceros. El valor de n será proporcionado por el usuario.

# Requisitos

# Solicitar al usuario la cantidad de números que desea introducir.
# Validar que los valores introducidos sean numéricos enteros.
# Utilizar tres variables para contar los números positivos, negativos y ceros.
# Utilizar un bucle para solicitar y clasificar los números introducidos.
# Comparar cada número introducido para clasificarlo correctamente.
# Mostrar al finalizar las cantidades de números positivos, negativos y ceros.

print("\033c", end="")

print("\n---------------- Ejercicio 4 ---------------")
print("-------------- Contador números ---------------\n")

cont_0: int = 0
cont_neg: int = 0
cont_pos: int = 0

while True:
    try:
        numero: int = int(input("Introduce la cantidad de números que quieres contar: "))
        if numero > 0:
            break
    except ValueError:
        print("Por favor, introduce un valor numérico.")

for i in range(1, numero + 1):
    while True:
        try:
            entrada: int = int(input(f"Introduce un número {i} de {numero}: "))
            break
        except ValueError:
            print("Por favor, introduce un valor numérico.")

    if numero == 0:
        cont_0 += 1
    elif numero < 0:
        cont_neg += 1
    else:
        cont_pos += 1

print(f"\nHay {cont_0} de ceros")
print(f"Hay {cont_neg} de negativos")
print(f"Hay {cont_pos} de positivos")

print("\n")
