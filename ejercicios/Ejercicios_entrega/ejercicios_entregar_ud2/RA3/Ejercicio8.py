# Enunciado: Dada la siguiente lista, crear directamente una list comprehension que contenga únicamente los elementos de tipo str.

# mezcla = [1, "hola", 3.14, "mundo", True, "python"]
# Resultado esperado: ['hola', 'mundo', 'python']

# Pista: Utilizar isinstance(x, str) o type(x) == str.


print("\033c", end="")

print("\n-------------- Ejercicio 8 ---------------")
print("-------------- Sacar cadenas ---------------\n")

mezcla = [1, "hola", 3.14, "mundo", True, "python"]

solo_cadenas_instance = [i for i in mezcla if isinstance(i, str)]
solo_cadenas_type = [i for i in mezcla if type(i) == str]

print(f"Cadenas usando 'isinstance' {solo_cadenas_instance}")
print("\n")

print(f"Cadenas usando 'isinstance' {solo_cadenas_type}")
print("\n")