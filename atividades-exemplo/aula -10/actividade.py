# for i in range (1, 11):
#    print(i)

#for i in range(20, 0, -1):
    #range(inicio, fim, step de executar)
#       print(i)


#numero = int(input("Valor da tabuada: "))
#for i in range(0, 13):
 #      print(numero * i)

#soma = 1
#for i in range(0, 101):
#    soma += i
#    print(soma)

alunos= int(input("Alunos: "))
total = 0
for i in range(alunos):
    nota = float(input("Digite sua nota: "))
    total += nota

print("Media da nota da turma é", total/alunos)
