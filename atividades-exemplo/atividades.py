opcion = int(input("Dados do aluno: "))
match opcion:
    case 1:
        print("Cadastro")
    case 2:
        print("Consulta")
    case 3:
        print("Sair")
    case _:
        print("Sair")
print("Programado encerrado")

#exercicio 2
dia_da_semana = int(input("Informe da Semana: "))
match dia_da_semana:
    case 1:
        print("Domingo")
    case 2:
        print("Segunda")
    case 3:
        print("Terça")
    case 4:
        print("Quarta")
    case 5:
        print("Quinta")
    case 6:
        print("Sexta")
    case 7:
        print("Sabado")
    case _:
        print("Dia inexistente!")

#exercicio 3
meses = int(input("Mês do Ano: "))
match meses:
    case 1:
        print("Janeiro")
    case 2:
        print("Fevereiro")
    case 3:
        print("Março")
    case 4:
        print("Abril")
    case 5:
        print("Maio")
    case 6:
        print("Junho")
    case 7:
        print("Julho")
    case 8:
        print("Agosto")
    case 9:
        print("Setembro")
    case 10:
        print("Outubro")
    case 11:
        print("Novembro")
    case 12:
        print("Dezembro")
    case _:
        print("Mês invalido")

#exemplo 4
cuenta = int(input("Como você deseja pagar?: "))
saldo = float(input("Sua saldo: "))
match cuenta:
    case 1:
        print("Saldo da cuenta: R$", saldo)
    case 2:
        print("Saque")
    case 3:
        print("Deposito")
    case 4:
        print("Pix")
    case 5:
        print("Sair")
    case _:
        print("Pagamento invalido")