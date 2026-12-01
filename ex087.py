matriz = [[], [], []]
for l in range(3):
    for c in range(3):
        n = int(input((f"Me fale um numero para a possição: {l, c}")))
        matriz[l].append(n)
print("=-="*20)
for i in range(3):
    print(f"[{matriz[i][0]}] [{matriz[i][1]}] [{matriz[i][2]}]")
