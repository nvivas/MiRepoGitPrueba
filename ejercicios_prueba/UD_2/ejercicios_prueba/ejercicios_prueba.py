from pickle import FALSE


print("\033c", end="")


print("-------------- BUCLE FOR ---------------------")
nombres: list[str] = ["Ana", "Carlos", "Juan"]

# Recorremos la lista de nombres y saludamos a cada uno
for nombre in nombres:
    print(f"Hola, {nombre}!")

# resultado: 
# Hola, Ana!
# Hola, Carlos!
# Hola, Juan!

print("-------------- RANGE ---------------------")

# Empezando en 5 y llegando hasta el 20, avanza de 2 en 2: 

print(list(range(5, 20, 2)))
# resultado: [5, 7, 9, 11, 13, 15, 17, 19]

print("-------------- BUCLE FOR CON RANGE ---------------------")

for i in range(5, 20, 2):
    print(i, end=" ")
# resultado: 5 7 9 11 13 15 17 19

# Empezando en 5 y llegando hasta el 0, avanza de -1 en -1: 
for i in range(5, 0, -1):
    print(i)

# Try , except
print("-------------- TRY , EXCEPT ---------------------")

is_entra: bool = False

if is_entra == True:
    try:
        # Pedimos al usuario los valores para el rango
        inicio: int = int(input("Introduce el límite inicial: "))
        fin: int = int(input("Introduce el límite final: "))
        salto: int = int(input("Introduce el salto: "))

        # Verificar que el salto no sea cero
        if salto == 0:
            print("El salto no puede ser 0. Intenta con otro valor.")
        else:
            # Imprimimos los números según los valores ingresados
            for i in range(inicio, fin, salto):
                print(f"Número: {i}")

    except ValueError:
        print("Por favor, introduce solo números enteros.")


print("-------------- BUCLE WHILE ---------------------")

contador: int = 1

# Mientras contador sea menor o igual a 5, imprimimos su valor
while contador <= 5:
    print(f"Contador: {contador}")
    contador += 1
  

contador: int = 1

print("-------------- BUCLE WHILE con BREAK---------------------")
# Imprimimos valores de contador y detenemos el bucle al llegar a 5
while contador <= 10:
    print(f"Contador: {contador}")
    if contador == 5:
        # Salimos del bucle cuando contador es 5
        break
    contador += 1

print("-------------- BUCLE FOR con CONTINUE---------------------")
# Imprimimos números del 1 al 5, excepto el número 3
for i in range(1, 6):
    if i == 3:
        # Saltamos el número 3
        continue
    print(f"Número: {i}")
  
print("-------------- BUCLE FOR con ELSE ---------------------")
# Buscar un número en una lista y usar else si no se encuentra
numeros: list[int] = [1, 2, 3, 4, 5]
buscado: int = 8

for numero in numeros:
    if numero == buscado:
        print(f"Encontrado: {buscado}")
        break
else:
    print("Número no encontrado en la lista.")

print("-------------- BUCLE FOR tabla multiplicar ---------------------")
# Imprimir una tabla de multiplicar usando bucles anidados
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j}")
    print("---")



while True: # Repetimos hasta que se ingrese un número válido
    try:
        # Pedimos al usuario que introduzca un número entero
        numero: int = int(input("Introduce un número entre 1 y 10 para la tabla de multiplicar: "))
        
        # Verificamos si el número está entre 1 y 10
        if 1 <= numero <= 10:
            break # Si es válido, salimos del bucle
        else:
            print("Por favor, introduce un número válido entre 1 y 10.")
            # Mostramos un mensaje si el número está fuera del rango
    except ValueError:
        print("Debes introducir un número entero.")
        # Capturamos y manejamos el error si el usuario ingresa un valor no numérico

# Imprimimos la tabla de multiplicar del número ingresado
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
    # Mostramos el producto de 'numero' por cada valor de 'i' del 1 al 10
  
  
  