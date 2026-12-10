# Jogo do Par ou Ímpar

from random import randint

cont = 0

while True:
    comp = randint(0, 10)
    jog = int(input("Digite um número: "))

    if 0 <= jog <= 10:
        soma = comp + jog
        pi = input("Par ou Ímpar? (P/I) ").strip().upper()[0]

        if pi == "P":
            if soma % 2 == 0:
                print(f"Você jogou {jog} e o computador {comp}. Total de {soma}. PAR")
                cont += 1
                print(f"VOCÊ VENCEU!\n"
                      f"Vamos jogar novamente.")

            else:
                print(f"Você jogou {jog} e o computador {comp}. Total de {soma}. ÍMPAR\n"
                      f"VOCÊ PERDEU!")
                break

        elif pi == "I":
            if soma % 2 != 0:
                print(f"Você jogou {jog} e o computador {comp}. Total de {soma}. ÍMPAR")
                cont += 1
                print(f"VOCÊ VENCEU!\n"
                      f"Vamos jogar novamente.")

            else:
                print(f"Você jogou {jog} e o computador {comp}. Total de {soma}. PAR\n"
                      f"VOCÊ PERDEU!")
                break

        else:
            print("Digite apenas P ou I!")

    else:
        print("Digite um número entre 0 e 10!")

print(f"GAME OVER! Você venceu {cont} vezes.")
