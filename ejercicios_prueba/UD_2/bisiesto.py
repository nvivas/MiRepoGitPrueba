# jercicio 2: Año Bisiesto
# Enunciado: Un año es bisiesto si es divisible por 4, excepto aquellos años que son divisibles por 100, a menos que también sean divisibles por 400. 
# Escribe un programa que pida al usuario un año y determine si es bisiesto o no. Asegúrate de usar las condiciones correctas para esta evaluación.

print("\033c", end="")
anio: int = int(input("Introduce el año: "))

if anio % 4 == 0:
    if anio % 100 == 0:
        if anio % 400 == 0:
            print("Es bisiesto")
        else:
            print("No es bisiesto")
    else:
        print("Es bisiesto")
else:
    print("No es bisiesto")
    