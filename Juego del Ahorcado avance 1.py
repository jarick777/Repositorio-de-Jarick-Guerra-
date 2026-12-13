print("======================")
print("  JUEGO DEL AHORCADO")
print("======================")

palabra_secreta = "sol"
intentos_disponibles = 5
letra1 = "_"
letra2 = "_"
letra3 = "_"

while intentos_disponibles > 0:

    letra = input("Escribe una letra: ").lower().strip()

    if letra in palabra_secreta:

        if letra == "s":
            letra1 = "s"
        
        if letra == "o":
            letra2 = "o"
        
        if letra == "l":
            letra3 = "l" 
        print("Palabra:", letra1, letra2, letra3)

        print("¡CORRECTO!")
        print("Te quedan:", intentos_disponibles, "intentos")

    else:
        print("INCORRECTO")
        intentos_disponibles = intentos_disponibles - 1
        print("Te quedan:", intentos_disponibles, "intentos")
        print("Palabra:", letra1, letra2, letra3)
# Comprobar si ganó
    if letra1 == "s" and letra2 == "o" and letra3 == "l":
        print("¡GANASTE!")
        break
# Comprobar si perdió
if intentos_disponibles == 0:
    print("¡PERDISTE!")
    print("La palabra era:", palabra_secreta)
