valor_do_saque = float(input("Sua valor do saque: "))
if(valor_do_saque <= 300):
    print("Saque autorizado")
else:
    print("Saque não autorizado")



saldo = 450.63
saque = float(input("Sua valor do saque: "))

if(saque <= saldo):
    print("Saque autorizado de: R$", saque)
else:
    print("Saque não autorizado")
    velocidade_veiculo = float(input("Iforme a sua velocidade atual: "))
    if(velocidade_veiculo > 80.0):
        print("Você esta acima da velocidade permitida!")