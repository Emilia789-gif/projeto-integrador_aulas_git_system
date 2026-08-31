peso = float(input("Digite o sua peso: "))
altura = float(input("Digite a sua altura: "))

IMC = peso / (altura ** altura)
print("Seu IMC é:", IMC)

if IMC >= 30:
    print("Obesidade")
elif IMC >= 25:
    print("Sobrepeso")
elif IMC >= 18.5:
    print("Peso ideal")
else:
    print("Abaixo de peso")

#exercicio pratico
opcion = int(input("Qual é sua bolo: "))
match opcion:
    case 1 : 
        print("Bolo de Brigadeiro")
    case 2:
        print("Bolo de Chocoflan")
    case 3:
        print("Bolo frio com biscoitos")
    case _:
        print("Codigo não esta dentro das especificações")
print("Programa encerrado")