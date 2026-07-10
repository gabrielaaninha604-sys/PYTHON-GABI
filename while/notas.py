#otas de Ana Gabriela
# 2 BIMESTRE
# Programa para calcular a média de notas dos alunos


# Pedir quantidade de alunos - 
# Primeiro criar uma variável 
# que pergunte quantos alunos 
# tem, na turma. Int - vai ser 
# por ser número inteiro e input: escrita.
quantidade_alunos = int(input("Quantos alunos tem na turma? "))


# Acumulador para somar as médias - 
# o somador de todas as médias, 
# inicializa em 0, pois o atributo 
# é qualquer quantidade é qualquer 
# valor que for calculado em relação às médias.
soma_medias = 0


# Contador de alunos - 
# o contador ele vai ser inicializado em 0, 
# para resultar no total de quantidades de 
# alunos, ou seja, será o inicio de contagem. 
# ex: contador se inicializa em 2 ou 3.
contador_alunos = 0


# Loop while para cada aluno - 
# Enquanto o contador_alunos se 
# imicializa em 0, mas for maior 
# que a quantidades de alunos, 
# irá repetir mais um aluno. 
while contador_alunos < quantidade_alunos:
    contador_alunos += 1
    print(f"\n--- Aluno {contador_alunos} ---")


# Depois disso através da adição de cada aluno 
# dependendo da quantidade_alunos foi respondida, 
# vai ser perguntado a nota de cada aluno para o úsuario.
    quantidade_notas = int(input("Quantas notas esse aluno tem? "))
   
    # Contador de notas
    # O contador de notas - inicializa 0
    # soma de notas - inicializa 0
    contador_notas = 0
    soma_notas = 0
   
    # Loop while para cada nota
    while contador_notas < quantidade_notas:
        nota = float(input(f"Digite a nota {contador_notas + 1}: "))
        soma_notas += nota
        contador_notas += 1
   
    # Calcular média do aluno
    media_aluno = soma_notas / quantidade_notas
    print(f"Média do aluno {contador_alunos}: {media_aluno:.2f}")
   
    # Acumular a média
    soma_medias += media_aluno




media_geral = soma_medias / quantidade_alunos
print(f"\n=== RESULTADO FINAL ===")
print(f"Média geral da turma: {media_geral:.2f}")


