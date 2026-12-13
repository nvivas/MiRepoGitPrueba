# Ejercicio 1: Clasificación de Triángulos
# Enunciado: Escribe un programa que solicite al usuario tres números correspondientes a los lados de un triángulo. 
# El programa debe determinar si el triángulo es equilátero (todos los lados iguales), isósceles (dos lados iguales) o escaleno 
# (todos los lados diferentes). Usa condicionales para evaluar estas características.

lado_a: int = int(input("Introduce el lado del triángulo: "))
lado_b: int = int(input("Introduce el segundo lado del triángulo: "))
lado_c: int = int(input("Introduce el tercer lado del triángulo: "))

if lado_a == lado_b == lado_c:
    print("Es un triángulo equilátero")
elif lado_a != lado_b and lado_b != lado_c and lado_a != lado_c:
    print("Es un triángulo escaleno")
else:
    print("Es un triángulo isósceles")