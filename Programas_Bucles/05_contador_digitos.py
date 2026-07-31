num = int(input("Número entero: "))

if num == 0:
    digitos = 1
else:
    num = abs(num)
    digitos = 0

    while num != 0:
        num //= 10
        digitos += 1

print("El número tiene", digitos, "dígitos")
