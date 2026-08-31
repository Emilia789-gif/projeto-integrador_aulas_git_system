    #Criando uma matriz em TypeScript
#Uma matriz em Python é declarada como [list[int]] - um vetor de vectores
numeros: list[list[int]] = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
#Cada linha é um vetor interno
print(numeros[0])
print(numeros[1])
print(numeros[2])

   #Acessando elementos da matriz
#Para acesar um elemento, usamos dois indices: linhas e coluna.
numeros : list[list[int]] = [
    [10, 20, 30], # 10-> linha 0, coluna 0
    [40, 50, 60], # 60-> linha 1, coluna 2
    [70, 80, 90]  # 70-> linha 2, columa 0
]
print(numeros[0][0])
print(numeros[1][2])
print(numeros[2][0])
#A sintaxe é: matriz[linhas][colunas]

   #Alterando um valor na matriz
#Alterando o valor na posição[1][0]
numeros[1][0] = 100
print("Depois.")
print(numeros[0]) 
print(numeros[1])
#numeros[linha][coluna = novo valor]
#numero[1][0]-> linha 1, coluna 0... Valor alterando: 30 -> 100
  
   #Quantidade de linhas
#Para descobrir quantas linhas uma matriz possui, usamos a propriedade length
total_linhas = len(numeros)
print(total_linhas)
#A propriedade length retorna o numero de vetores internos 

   #Quantidade de colunas
#Para saber quantas culunas uma matriz
colunas = len(numeros[0])
print(colunas)

     #Percorrendo uma linha com for
#Podemos usar um for para percorrer todos os elementos de uma linha especificas
for col in range(len(numeros[0])):
    print(numeros[0][col])
#Numero[0]acessa a primeira linha. O for percorre cada coluna dessa linha.

      #Percorrendo toda a matriz
for i in range(len(numeros)):
    for i in range(len(numeros[i])):
        print(numeros[i])
