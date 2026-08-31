print("1-centrimetros")
print("2-quilometros")
print("3-milemetros")

distancia = int(input("digite uma das opções acima para convertir a metragem: "))
valor_metros = float(input("Digite o valor em metros: "))
match distancia:
    case 1:
        valor_cent = valor_metros * 100
        print("A sua converção para centimetros ficou:", valor_cent)
    case 2:
        valor_km = valor_metros / 1000
        print("A sua converção para quilimetros ficou:", valor_km)
    case 3:
        valor_ml = valor_metros * 1000
        print("A sua converçao para milimetros ficou:", valor_ml)
    case _:
        print("Error...")    