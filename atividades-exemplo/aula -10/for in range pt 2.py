alunos = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"]
print(alunos[0]),
print(alunos[4]),
print(alunos[3]),
notas = [8, 7, 5, 9, 6]
print(notas [0]),
print(notas [4]),
print(notas[3]),
presencas = [True, True, False, True]
print(presencas [0]),
print(presencas[2]),
print(presencas[1])

#Vetor de textos
nomes : list[str] = ["Ana", "Bruno", "Carlos"]
print(nomes[0]),
print(nomes[1]),
print(nomes[2]),

#Vetor de numeros
notas : list[int] = [8, 7, 9]
notas : list[float] = [7.5, 9.7]
print(notas[0]),
print(notas[1]),

#Vetor de valores logicos
concluido : list[bool] = [True, False, True]
print(concluido[0]),
print(concluido[1]),

#Alterando um elementos
aluno : list[str] = ["Alex", "Maria", "Lucas"]
notas : list[float] = [7.5, 4.0, 2.1]
aluno[1] = "Alexander"
print(aluno)
print(notas[0])

#Propriedade Len
frutas : list[str] = ["Maçã", "Banana", "Laranja"]
print(len(frutas))

#Prpriedade append
nomes : list[str] = ["Ana", "Maximiliano"]
nomes.append("Carlos")
print(nomes)

#Metodo insert
nomes : list[str] = ["Jesus", "Alejandro"]
nomes.insert(0, "Konayke")
print(nomes)

#Metodo pop
nomes : list[str] = ["Ana", "Bruno", "Carlos"]
nomes.pop()
print(nomes)

#Metodo remove
nomes : list[str] = ["Lucas", "Antonela", "Carlos"]
nomes.remove("Lucas")
print(nomes)

#Adicionando dados informados pelo usuarios
nomes : list[str] = []

nome1 = input("Digite o primeiro nome: ")
nome2 = input("Digite o segundo nome: ")
nome3 = input("Digite o terceiro nome: ")

nomes.append(nome1),
nomes.append(nome2),
nomes.append(nome3),

print(nomes)