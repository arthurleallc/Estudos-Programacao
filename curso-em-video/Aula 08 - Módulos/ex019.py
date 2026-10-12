# Sorteando um item na lista

from random import choice
alunos = (
    input("Primeiro aluno: "),
    input("Segundo aluno: "),
    input("Terceiro aluno: "),
    input("Quarto aluno: "),
)

print(f"O aluno escolhido foi {choice(alunos)}")
