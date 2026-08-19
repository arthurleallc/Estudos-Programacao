#Sorteando uma ordem na lista

from random import shuffle
alunos=[
    input("Primeiro aluno: "),
    input("Segundo aluno: "),
    input("Terceiro aluno: "),
    input("Quarto aluno: "),
]
shuffle(alunos)
print("A ordem de apresentação será:",", ".join(alunos))

#print(f"A ordem de apresentação será:")
#for aluno in alunos:
    #print(aluno)
