# Ejercicio 3: Comparación de Tres Números
# Enunciado: Escribe un programa que solicite al usuario tres números y determine cuál es el mayor, cuál es el menor o si los tres son iguales. 
# Usa estructuras condicionales para comparar los tres valores.

# Este ejercicio también se puede resolver utilizando las funciones max() y min(), que son funciones integradas (built-in) en Python, 
# lo que significa que están disponibles de forma predeterminada en el lenguaje y no requieren importar ninguna librería o módulo adicional para utilizarlas.
# Estas funciones son parte del conjunto de funciones estándar de Python, # diseñadas para operar con diferentes tipos de datos como enteros, flotantes, 
# listas y tuplas. max() devuelve el valor más alto entre los argumentos proporcionados. min() devuelve el valor más bajo entre los argumentos proporcionados. 
# En las soluciones tendrás la forma de hacerlo con ellas, aunque veremos este tipo de funciones en la tercera unidad.

print("\033c", end="")

num_a: int = int(input("Introduce el primer número: "))
num_b: int = int(input("Introduce el segundo número: "))
num_c: int = int(input("Introduce el tercer número: "))


aux: int = 0

if num_a == num_b and num_b == num_c:
    print("Los números son iguales")

elif num_a > num_b:
    aux = num_b
    num_b = num_a
    num_a = aux
    
    mayor = num_c if num_c > num_b else num_b
    print("El número mayor es", mayor)

    menor = num_c if num_c < num_a else num_a
    print("El número menor es", menor)

elif num_b > num_c:
    print("El número mayor es", num_b)
    print("El número menor es", num_a)
else:
    print("El número mayor es", num_c)
    print("El número menor es", num_a)

print("------------------------------------")

x: int = int(input("Introduce el primer número: "))
y: int = int(input("Introduce el segundo número: "))
z: int = int(input("Introduce el tercer número: "))

if x == y == z:
    print("Todos los números son iguales.")
else:
    mayor: int = max(x, y, z)
    menor: int = min(x, y, z)
    print(f"El número mayor es {mayor}")
    print(f"El número menor es {menor}")        
