#Sorteando um item na lista

from random import choice
#p1=input("Primeiro aluno: ")
#p2=input("Segundo aluno: ")
#p3=input("Terceiro aluno: ")
#p4=input("Quarto aluno: ")
#print(f"O aluno escolhido foi: {choice([p1,p2,p3,p4])}")

alunos=[
    input("Primeiro aluno: "),
    input("Segundo aluno: "),
    input("Terceiro aluno: "),
    input("Quarto aluno: "),
]
print(f"O aluno escolhido foi {choice(alunos)}")