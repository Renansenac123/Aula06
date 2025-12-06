# 5 alunos e cada aluno terá 3 notas com média calculádas: while
i = 1
while i<=5:
    nome = input(f"{i}º Nome: ")
    notas = []
    soma = 0
    for j in range(1,4):
        nota = float(input(f"Digite a Primeira {j}: "))
        notas.append(nota)
        soma += nota
        media = soma/3
        print(f"Média: {media}")
        i = i + 1