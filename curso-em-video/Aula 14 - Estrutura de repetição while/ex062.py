# Super Progressão Aritmética v3.0

primtermo = int(input("Primeiro termo: "))
razao = int(input("Razão: "))
decimo = primtermo + 9 * razao
contador = 10

while primtermo != decimo:
    print(f"{primtermo}", end=" → ")
    primtermo += razao

print(f"{primtermo}", end=" → ")
print("PAUSA")

termos = int(input("Quantos termos adicionais você quer mostrar? "))

while termos != 0:
    for i in range(termos):
        primtermo += razao
        print(f"{primtermo}", end=" → ")
    print("PAUSA")

    contador += termos
    termos = int(input("Quantos termos adicionais você quer mostrar? "))

print(f"Progressão Aritmética finalizada com {contador} termos.")
