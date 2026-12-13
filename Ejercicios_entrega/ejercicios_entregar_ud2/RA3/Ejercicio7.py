# Ejercicio 7. Divisibles por 5 entre 1 y 100 
# Enunciado: Convertir el siguiente programa a una list comprehension equivalente y comprobar que el resultado es el mismo.


# divisibles = [] 
# for i in range(1, 101): 
#      if i % 5 ==0:
#      divisibles.append(i) 
# print(divisibles)

# La solución final deberá crear la lista divisibles mediante una comprensión de listas, sin utilizar un bucle for convencional para construirla.

# Resultado esperado: [5, 10, 15, ..., 100]

print("\033c", end="")

print("\n---------------- Ejercicio 7 ---------------")
print("-------------- Divisibles entre 5 ---------------\n")

print("------- Ejecución con for -------")
divisibles = [] 
for i in range(1, 101): 
    if i % 5 ==0:
        divisibles.append(i) 
print(divisibles)

print("\n------- Ejecución con list comprehension -------")
divisible = [i for i in range(1, 101) if i % 5 == 0]
print(divisible)
print()
