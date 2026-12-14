# Ejercicio 3. Juego de la tabla de multiplicar
# Enunciado: Crea un programa que pida a un usuario una tabla de multiplicar (por ejemplo, la del 7), 
# le pregunte aleatoriamente cada número de la tabla (del 1 al 10) y compruebe si la respuesta es correcta. Si acierta, el programa formulará otra pregunta. 
# Si falla, volverá a preguntar sobre ese mismo número hasta que acierte. 
# El programa finalizará cuando haya respondido correctamente todas las multiplicaciones de esa tabla.

# Requisitos

# Solicitar al usuario que introduzca un número entre 1 y 10 para preguntarle su tabla de multiplicar.
# Utilizar una lista para llevar un registro de los números ya preguntados.
# Utilizar la función random.choice() para seleccionar aleatoriamente los números.
# Volver a formular una pregunta incorrectamente contestada hasta que se responda bien.
# Mostrar un mensaje final indicando que se ha completado la tabla.

import random

print("\033c", end="")

print("\n---------------- Ejercicio 3 ---------------")
print("----------- Tabla de multiplicar ---------------\n")

lista_usados = []
acertado: bool

while True:
    try:
        numero: int = int(input("Introduce un número del 1 al 10: "))
        if 0 < numero < 11:
            break
    except ValueError:
        print("Por favor, introduce valores numéricos.")
        continue

while len(lista_usados) < 10:
    pendientes = [n for n in range(1, 11) if n not in lista_usados]
    n = random.choice(pendientes)
    
    acertado = False
    while not acertado:
        try:
            respuesta = int(input(f"¿Cuánto es {numero} x {n}? "))
        except ValueError:
            print("Por favor, introduce valores numéricos.")
            continue

        if respuesta == numero * n:
            print("¡Correcto!")
            acertado = True
        else:
            print("Incorrecto, inténtalo de nuevo.")

    lista_usados.append(n)
print("\n")
