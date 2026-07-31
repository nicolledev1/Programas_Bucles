while True:
    print("\n1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

    op = int(input("Opción: "))

    if op == 5:
        break

    if op < 1 or op > 5:
        print("Opción no válida")
        continue

    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))

    match op:
        case 1:
            print("Resultado:", a + b)
        case 2:
            print("Resultado:", a - b)
        case 3:
            print("Resultado:", a * b)
        case 4:
            if b != 0:
                print("Resultado:", a / b)
            else:
                print("Error: división por cero")

    respuesta = input("¿Desea continuar? (s/n): ").lower()

    if respuesta == "n":
        break

print("Calculadora finalizada")
