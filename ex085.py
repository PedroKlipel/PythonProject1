cont = menor = maior = 0
dados = []
pessoas = []
nomeP = []
nomeM = []
while True:
    nome = str(input("Nome: "))
    peso = int(input("Peso: "))
    dados.append(nome)
    dados.append(peso)
    pessoas.append(dados[:])
    cont += 1
    if cont == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
    dados.clear()
    continuar = " "
    while continuar not in "SN":
        continuar = str(input("Quer continuar? [S/N] ")).strip().upper()[0]
    if continuar in "N":
        break
for p in pessoas:
    if p[1] == maior:
        nomeM.append(p[0])
    if p[1] == menor:
        nomeP.append(p[0])
print("=-=" * 20)
print(f"Você cadastrou {cont} pessoas")
print(f"O maior peso foi de {maior} KG. Pela(s) pessoa(s) {nomeM}")
print(f"O menor peso foi de {menor} KG. Pela(s) pessoa(s) {nomeP}")
