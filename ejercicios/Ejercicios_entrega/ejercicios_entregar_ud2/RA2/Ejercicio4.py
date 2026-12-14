# Ejercicio 4. Juego de adivinar el número
# Enunciado: Desarrollar un programa en Python que simule el juego de adivinar un número secreto. El programa tiene un número secreto entre 1 y 100
#  y el jugador debe introducir números hasta adivinarlo. Después de cada intento, el programa debe indicar si el número es demasiado bajo, demasiado alto o correcto.

# Requisitos

# Definir el número secreto mediante la variable numero_secreto = 69.
# Crear una lista inicialmente vacía llamada jugadas para guardar los números introducidos, respetando su orden.
# Antes de pedir cada nuevo número, mostrar la lista de jugadas anteriores. Antes de la primera jugada debe mostrarse [].
# Solicitar al usuario, mediante input(), un número entero entre 1 y 100 en cada intento.
# Guardar cada número introducido en jugadas, utilizando append().
# Comparar el intento con el número secreto y mostrar «Demasiado bajo», «Demasiado alto» o «¡Correcto!», según corresponda.
# Repetir las preguntas con un bucle while hasta que el jugador acierte. 
# Al acertar, mostrar el número total de intentos, la lista completa de jugadas y una valoración según el número de intentos.

# De 1 a 3	Increíble
# De 4 a 6	Muy bien
# De 7 a 10	Bien
# Más de 10	Sigue practicando
print("\033c", end="")

import random

# numero_secreto: int = random.randint(1, 100)
numero_secreto: int = 69
lista: list[int] = []
adivina: int = 0
cont: int = 0


print("\n---------------- Ejercicio 4 ---------------")
print("----------- Juego de adivinar el número ---------------")

print("\n--- ADIVINA EL NÚMERO ---")
print("Estoy pensando en un número entre 1 y 100...")

while numero_secreto != adivina:
  cont += 1
  print(f"Jugadas anteriores: {lista}")
  adivina = int(input(f"Intento {cont}: "))
  lista.append(adivina)
  if adivina > numero_secreto:
    print(f"{adivina} -> Demasiado alto")
  elif adivina < numero_secreto:
    print(f"{adivina} -> Demasiado bajo")
  else:
    print(f"{adivina} -> ¡Correcto!")
    print("--- Resultado ---")
    print(f"Adivinaste en {cont} intento" if cont == 1 else f"Adivinaste en {cont} intentos")
    print(f"Jugadas realizadas: {lista}")

valoracion: str = ""
if cont <= 3:
  valoracion = "¡INCREÍBLE!"
elif cont <= 6:
  valoracion = "¡MUY BIEN!"
elif cont <= 10:
  valoracion = "¡BIEN!"
else:
  valoracion = "Sigue practicando"

print(f"Valoracion: {valoracion}\n")