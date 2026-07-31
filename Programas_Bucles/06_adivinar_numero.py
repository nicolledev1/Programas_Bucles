# Adivinar un número aleatorio entre 1 y 100

import random

numero_secreto = random.randint(1, 100)
intentos = 0

print("Adivina el número entre 1 y 100.")

while True:
    intento = int(input("Escribe tu intento: "))
    intentos += 1

    if intento < numero_secreto:
        print("El número secreto es mayor.")
    elif intento > numero_secreto:
        print("El número secreto es menor.")
    else:
        print("¡Correcto! Adivinaste en", intentos, "intentos.")
        break
