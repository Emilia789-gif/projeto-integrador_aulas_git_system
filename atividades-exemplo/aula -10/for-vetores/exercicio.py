alunos: list[str]=[
    "Ana",
    "Bruno",
    "Carlos",
]
for i in range(len(alunos)):
    print(alunos[i])


#Exibindo indice e elemento
frutas : list[str]=[
    "Maçã",
    "Banana",
    "Laranja"
]
for i in range(len(frutas)):
    print("Indice:", i)
    print("Frutas:", frutas[i])


#Lista numerada
produtos : list[str] = [
    "Arroz",
    "Feijão",
    "Leite"
]
for i in range(len(produtos)):
    print(i+1, "-", produtos[i])


#Cadastrando valores con for
nomes : list[str] = []
for i in range(5):
    nome = input("Digite um nome: ")
    nomes.append(nome)
    print(nomes)


#Cadastro com numeração
nomes : list[str] = []
for i in range(5):
    nome = input("Digite o nome: ")
    print(i+1, "-", nome)
    nomes.append(nome)
    print(nomes)


#Cadastrar e depois listar
alunos : list[str] = []
for i in range(3):
    nome = input("Digite o nome do aluno: ")
    print(i+1, "-", nome)
    alunos.append(nome)
    print("=====ALUNOS=====")
for i in range(len(alunos)):
    print(i+1, "-", alunos[i])
#O primeiro laço cadastra os valores.
#O segundo laço exibe os valores cadastrados.


#Contando elementos
idades: list[int] = [15, 18, 21, 12, 30]
maioresidade = 0
for i in range(len(idades)):
    if(idades[i] >= 18):
        maioresidade += 1
    print("Maiores de idade:", maioresidade)


#Pesquisa sequencial
nomes: list[str] = ["Ana", "Bruno", "Carlos"]
pesquisa = "Bruno"
encontrado = False
for i in range(len(nomes)):
    if(nomes[i] == pesquisa):
        encontrado = True
print("Encontrado:", pesquisa)

