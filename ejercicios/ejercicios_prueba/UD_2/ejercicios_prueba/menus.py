print("\033c", end="")

while True:
    try:
        # Menú en un bucle para repetirse hasta que el usuario elija salir
        print("\nMenú de opciones:")
        print("1. Opción 1")
        print("2. Opción 2")
        print("3. Salir")

        opcion: int = int(input("Elige una opción (1, 2, 3): "))

        if opcion == 1:
            print("Has elegido la Opción 1.")
        elif opcion == 2:
            print("Has elegido la Opción 2.")
        elif opcion == 3:
            print("Saliendo del programa...")
            break # Salimos del bucle y finalizamos el programa
        else:
            print("Opción no válida. Elige 1, 2 o 3.")

    except ValueError:
        print("Error: Debes introducir un número entero.")
  
  