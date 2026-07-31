N = int(input("Número positivo: "))
i = 1

while True:
    print(i ** 2, end=" ")
    i += 1

    if i > N:
        break

print("\nSecuencia de cuadrados hasta", N)
