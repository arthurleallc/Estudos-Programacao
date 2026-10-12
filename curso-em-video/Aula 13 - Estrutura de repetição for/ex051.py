# Progressão Aritmética

primtermo = int(input("Primeiro termo: "))
razao = int(input("Razão: "))
decimo = primtermo + 10 * razao

for contador in range (primtermo, decimo, razao):
    print(f"{contador}", end = " → ")
print("ACABOU")
