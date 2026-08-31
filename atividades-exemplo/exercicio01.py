idade = int(input("Idade do idade: "))
if(idade>= 18):
    print("Você é maior de idade:", idade)

    #exercicio 2
    nota = 15
    if(nota >= 6):
        print("Aluno aprovado:", nota >= 6)

    valor_com_desconto = float(input("Valor sua compra: "))
    valor_sem_desconto =  valor_com_desconto * 0.10
    if(valor_sem_desconto >= 200):
        valor_com_desconto = valor_sem_desconto - valor_sem_desconto
        print("Você recebeu desconto:")
        print(" A sua compra ficou de R$:", valor_sem_desconto)
        print("Por apenas: R$:", valor_com_desconto)
    else:
        print("Você não recebeu desconto")
        print("Sua compro ficou em: R$", valor_sem_desconto)
    
