# Ejercicio 4: Sistema de Notas
# Enunciado: Escribe un programa que convierta una puntuación numérica en una letra de calificación. 
# Pide al usuario una puntuación (por ejemplo, entre 0 y 100) y convierte esa puntuación en una letra según la escala A, B, C, D, F. 
# Usa condicionales para clasificar la puntuación.

nota: int = int(input("Introude un número del 0 al 100: "))

if nota < 0 or nota > 100:
    print(f"La nota {nota} no es correcta")
else:
    if nota >= 0 or nota < 60:
        print("Calificación: F")
    elif nota >= 60 or nota < 70:
        print("Calificación: D")
    elif nota >= 70 or nota < 80:
        print("Calificación: C")
    elif nota >= 80 or nota < 90:
        print("Calificación: B")
    else:
        print("Calificación: A")