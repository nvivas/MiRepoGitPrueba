coordenada = (0, 1)
match coordenada:
    case (0, 0):
        print("Coordenada en origen")
    case (a, 1):
        print(f"Coordenada en eje x: {a}")
    case (1, y):
        print(f"Coordenada en eje y: {y}")
    case (x, y):
        print(f"Coordenada en: {x}, {y}")
    case _:
        print("Error")