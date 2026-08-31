#Encontrando a posição
nomes: list[str]= ["Ana", "Bruno", "Carlos"]
pesquisa = "Carlos"
posicao = -1
for i in range(len(nomes)):
    if(nomes[i]==pesquisa):
        posicao = i
print(posicao)
#Usamos -1 para representar que nenhuma posição foi encontrado

#Interrompendo a pesquisa com break
for i in range(len(nomes)):
    if(nomes[i]==pesquisa):
        posicao = i
        print(posicao)
        break
#O break encerra o laço imediantemente.

#Encontrando o maior valor
numeros: list[int] = [8, 3, 15, 6, 10]
maior = numeros[0]
for i in range(len(numeros)):
    if(numeros[i]>maior):
        maior = numeros[i]
print("Maior valor:", maior)

#Não inicia maior ou menor com zero
