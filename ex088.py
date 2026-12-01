matriz = [[], [], []]
par = list()
maior = 0
soma = 0
for linha in range(3):
    for coluna in range(3):
        n = int(input(f"Me fale um número para posição: {linha, coluna}"))
        if n % 2 == 0:
            par.append(n)
        matriz[linha].append(n)

print("=--=" * 20)
for ma in range(3):
    print(f"[ {matriz[ma][0]} ] [ {matriz[ma][1]} ] [ {matriz[ma][2]} ]")
print("=--=" * 20)

for p in par:
    soma += p
for c in range(3):
    if c == 0:
        maior = matriz[1][c]
    else:
        if matriz[1][c] > maior:
            maior = matriz[1][c]
soma3 = matriz[0][2] + matriz[1][2] + matriz[2][2]

print(f"A soma de todos os números pares é de {soma}")
print(f"A soma da 3 coluna é de {soma3}")
print(f"O maior número da segunda linha é {maior}")
