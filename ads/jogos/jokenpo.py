from random import choice
from time import sleep

jokenpo = ("pedra", "papel", "tesoura")
computador = choice(jokenpo)

jogador = input(
    "Pedra\n"
    "Papel\n"
    "Tesoura\n"
    "Qual você escolhe? "
).lower()

if (
    jogador == "pedra" and computador == "tesoura" or
    jogador == "papel" and computador == "pedra" or
    jogador == "tesoura" and computador == "papel"
):

    resultado = (
        f"Você ganhou! Escolhi {computador.capitalize()} "
        f"e você {jogador.capitalize()}."
    )

elif (
    computador == "pedra" and jogador == "tesoura" or
    computador == "papel" and jogador == "pedra" or
    computador == "tesoura" and jogador == "papel"
):

    resultado = (
        f"Você perdeu! Escolhi {computador.capitalize()} "
        f"e você {jogador.capitalize()}."
    )

elif jogador in jokenpo:
    resultado = f"Empate! Escolhemos {jogador.capitalize()}."

else:
    resultado = "Opção inválida!"

if jogador in jokenpo:
    print("JO", end=" ")
    sleep(0.5)
    print("KEN", end=" ")
    sleep(0.5)
    print("PO!!!")

print(resultado)
