# Ejercicio 4: Tabla de multiplicar personalizada
# Descripción: Escribe un programa que pida al usuario un número n y muestre la tabla de multiplicar de ese número del 1 al 10. 
# Si el usuario introduce un número fuera del rango 1 a 10, se le debe pedir que vuelva a introducir un número válido.
# Objetivo: Practicar el control de la entrada del usuario usando un bucle while y condicionales para validaciones.

numero: int = 0
while numero <= 0:
    numero = int(input("Error. Introduce un número positivo: "))

for i in range(1, 11):
    print(f"{numero} x {i} = {i*numero}")


