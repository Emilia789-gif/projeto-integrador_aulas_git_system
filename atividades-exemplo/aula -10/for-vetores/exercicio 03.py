nomes : list[str] = []
for i in range(5):
     nomes_cidade = input("Digite da ciudade: ")
     nomes.append(nomes_cidade)
for i in range(len(nomes)):
        print(i+1, "-", nomes[i])