# Progressão Aritmética v2.0

primtermo = int(input("Primeiro valor: "))
razao = int(input("Razão: "))
decimo = primtermo + 10 * razao

while primtermo != decimo:
    print(f"{primtermo}", end=" → ")
    primtermo += razao

print("ACABOU")
