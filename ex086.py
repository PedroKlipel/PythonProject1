numeros = [[],[]] #1 lista par, 2 lista impar
for n in range(7):
    num = int(input("Me fale um numero: "))
    if num % 2 == 0:
        numeros[0].append(num)
    else:
        numeros[1].append(num)
numeros[0].sort()
numeros[1].sort()
print(f"Números pares: {numeros[0]}")
print(f"Números impares: {numeros[1]}")
