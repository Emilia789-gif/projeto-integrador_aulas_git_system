tempo = "chovendo"
if(tempo=="chovendo"):
    print("Vou levar o guadar chuva:", tempo=="chovendo")


#exercicio
idade = int(input("Digite sua idade: "))
possui_ingresso = True
if (idade >= 12 and possui_ingresso == True):
    print("Você tem ingresso")
else:
    print("Entrada não disponível")


#exercicio
idade = int(input("Digito sua idade: "))
possui_autorizacao = False
if(idade >= 16 or possui_autorizacao == True):
    print("Acesso permitido!")
else:
    print("Acesso negado")


#exemplo final
nota = float(input("Digite a nota: "))
if(nota >= 9):
    print("Excelente")
elif(nota >= 6):
    print("Aprovado")
else:
    print("Reprovado")