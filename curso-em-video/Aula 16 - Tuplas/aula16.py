lanche = ("Hambúrguer", "Suco", "Pizza", "Pudim")

print(lanche)

print(len(lanche))

for comida in lanche:
    print(comida)

for cont in range (0, len(lanche)):
    print(cont)
    print(lanche[cont])

for posicao, comida in enumerate(lanche):
    print(f"Vou comer {comida} da posição {posicao}")