# Menú de opciones: Agrega un menú para elegir entre "Un jugador", "Dos jugadores", y "Salir".
# Modo de juego para dos jugadores: Un jugador elige el número secreto y el otro intenta adivinarlo.
# Bucle para la repetición del menú: El menú se mantiene activo hasta que se elige salir.
# Bucle para el desarrollo del juego: No se termina el juego hasta que el jugador adivina el número secreto.
# Contador de intentos: Agrega un contador para informar cuántos intentos se han necesitado para adivinar el número.
# Mensajes mejorados: Proporciona información al jugador sobre si el número secreto es mayor o menor que el intento.
# Manejo de errores con try-except: Para asegurarte de que el usuario introduzca un número válido.
import random


print("\033c", end="")

while True:
    try:
        # Menú en un bucle para repetirse hasta que el usuario elija salir
        print("\nMenú de opciones:")
        print("1. Un jugador")
        print("2. Dos jugadores")
        print("3. Salir")

        opcion: int = int(input("Elige una opción (1, 2, 3): "))
        cont: int = 0
        if opcion == 1:
            print("Un jugador")
            secreto: int = random.randint(1, 100)
            adivina: int = 0
            while secreto != adivina:
                cont += 1
                print(f"\nIntento número {cont}")
                adivina: int = int(input("Elije un número para adivinar: "))
                if adivina > secreto:
                    print("El número es menor")
                elif adivina < secreto:
                    print("El número es mayor")
                else:
                    print(f"HAS ADIVINADO EL NÚMERO {secreto}")

        elif opcion == 2:
            print("Dos jugadores")
            secreto: int = int(input("Elije un número: "))
            adivina: int = 0
            while secreto != adivina:
                cont += 1
                print(f"\nIntento número {cont}")
                adivina: int = int(input("Elije un número para adivinar: "))
                if adivina > secreto:
                    print("El número es menor")
                elif adivina < secreto:
                    print("El número es mayor")
                else:
                    print(f"HAS ADIVINADO EL NÚMERO {secreto}")
        elif opcion == 3:
            print("Saliendo del programa...")
            break # Salimos del bucle y finalizamos el programa
        else:
            print("Opción no válida. Elige 1, 2 o 3.")

    except ValueError:
        print("Error: Debes introducir un número entero.")