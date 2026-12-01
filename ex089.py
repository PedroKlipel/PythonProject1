from random import randint
from time import sleep
sorte = []
resultado = []
numero = 0
jogos = int(input("Quantos jogos deseja jogar: "))
for i in range(jogos):
    sorte.clear()
    while len(sorte) < 6:
        numero = randint(1, 60)
        if numero not in sorte:
            sorte.append(numero)
    sorte.sort()
    resultado.append(sorte[:])
sleep(0.5)
print("-="*20)
for p in range(jogos):
    sleep(1)
    print(f"Resultado do jogo {p + 1}: {resultado[p]}")
