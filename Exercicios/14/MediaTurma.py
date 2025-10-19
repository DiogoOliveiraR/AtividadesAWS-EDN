def media_turma():
    
    notas = []
    total_alunos = int(input("Quantos alunos na turma? "))

    for i in range(total_alunos):
        nota = float(input(f"Digite a nota do aluno {i+1}: "))
        notas.append(nota)

    media = sum(notas) / total_alunos
    print(f"A média da turma é: {media:.2f}")

media_turma()