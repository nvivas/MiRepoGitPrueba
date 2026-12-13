# Ejercicio 6. Juego de operaciones aleatorias
# Enunciado: Diseña un programa para practicar operaciones matemáticas básicas (suma, resta y multiplicación). 
# El programa generará aleatoriamente dos números entre 1 y 10 y seleccionará aleatoriamente una operación. 
# El usuario deberá resolverla. Si responde correctamente, se presentará una nueva operación; si se equivoca, se repetirá la misma operación hasta que acierte. 
# El juego terminará cuando se hayan resuelto correctamente cuatro operaciones.

# Requisitos

# Generar dos números aleatorios entre 1 y 10.
# Seleccionar aleatoriamente la operación: suma (+), resta (-) o multiplicación (*).
# Comprobar si la respuesta introducida por el usuario es correcta.
# Repetir la misma pregunta mientras la respuesta sea incorrecta.
# Continuar hasta completar correctamente cuatro operaciones.
# Mostrar un mensaje de felicitación al finalizar.

print("\033c", end="")

print("\n---------------- Ejercicio 6 ---------------")
print("-------------- Operaciones aleatorias ---------------\n")

import random

operacion: list[str] = ["+", "-", "*"]
cont: int = 0

while cont < 4:
    n1: int = random.randint(1, 10)
    n2: int = random.randint(1, 10)
    signo: str = random.choice(operacion)

    if signo == "+":
        resultado = n1 + n2
    elif signo == "-":
        resultado = n1 - n2
    else:
        resultado = n1 * n2

    while True:
        try:
            respuesta = int(input(f"{n1} {signo} {n2} = "))
        except ValueError:
            print("Eso no es un número")
            continue

        if respuesta == resultado:
            break

        print("Incorrecto, inténtalo otra vez")

    cont += 1
    if cont < 4:
        print("Correcto, pasa a la siguiente operación.")
        print(f"Aciertos: {cont}")
    else:
        print("¡¡¡¡¡¡  FELICIDADES  !!!!!")
        print("\n")    
 

    

