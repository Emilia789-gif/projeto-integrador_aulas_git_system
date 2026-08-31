idade = int(input("Digite sua idade: "))
if(idade >= 18):
    print("Maior de idade")
else:
    print("Menor de idade")


#atidade 2
nota = float(input("Sua nota: "))
if(nota >= 9):
    print("Excelente")
elif(nota >= 6):
    print("Aprovado")
else:
    print("Reprovado")

#atidade 3:
valor_compra = float(input("Sua compra: "))
if(valor_compra >= 1.000):
    desconto = valor_compra * 0.9
    valor_total = valor_compra
    print("Valor total sua compra:", valor_total)
elif(valor_compra >= 600):
    desconto = valor_compra * 0.52
    valor_total = valor_compra - desconto
    print("Valor total sua compra:", valor_total)
else:
    print("Valor total da compra:", valor_compra, "\nSem Desconto")
