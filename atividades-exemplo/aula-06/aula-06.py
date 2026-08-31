idade = 20 
if(idade >= 18):
    print("Você é maior de idade:", idade >= 18)

    #exemplo 02
    nota = 8
    if(nota >= 6):
        print("Aluno aprovado:", nota >= 6)

        #exemplo 03
        valor_comprar = 250
        if(valor_comprar >= 200):
            print("Desconto liberado:", valor_comprar >= 200)

            #exemplo 04
            idade = 22
            if(idade >= 18):
                print("Entrada permitida:", idade >= 18)

        #exemplo 04
        idade = 20
        possuilngresso = True
        if(idade >= 18 and possuilngresso):
            print("Entrada autorizada:", idade >= 18 and possuilngresso)

        #exemplo 05
        possuicartao = False
        possuidinheiro = True
        if(possuicartao or possuidinheiro):
            print("Pagamento autorizado:", possuicartao or possuidinheiro)

        #exemplo 06
        idade = int(input("Digite sua idade: "))
        if(idade >= 18):
            print("Você pode tirar cateira de motorista:", idade >= 18)

        #exemplo 07
        idade = int(input("Digite sua idade: "))
        if(idade >= 18):
            print("Você pode tirar carteira de motorista:", idade >= 18)
        else:
            print("Você anida não pode tirar cateira de motorista:", idade >= 18)