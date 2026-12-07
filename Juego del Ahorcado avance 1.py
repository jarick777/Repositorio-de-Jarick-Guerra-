print("======================")
print("  JUEGO DEL AHORCADO")
print("======================")

palabra_secreta = "sol"
intentos_disponibles = 5

while intentos_disponibles > 0:

    letra = input("Escribe una letra: ").lower().strip()

    if letra in palabra_secreta:
        print("¡CORRECTO!")
        print("Te quedan:", intentos_disponibles, "intentos")

    else:
        print("INCORRECTO")
        intentos_disponibles = intentos_disponibles - 1
        print("Te quedan:", intentos_disponibles, "intentos")

print("Se terminaron los intentos.")