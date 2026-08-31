frutas : list[str] = ["Maça", "Banana", "Laranja", "Uva", "Melancia", "kiwi", "Tomate"]
print(frutas)
print(frutas[0])
print(frutas[2])
print(len(frutas))
print(frutas[3])

print(frutas[len(frutas)-1])

#atividade 02
alunos = ["Lucas", "Valentina", "Andres", "Antonela", "Victoria"]
print(alunos[0])
print(alunos[len(alunos)-1])
alunos[2]=input("Digite do alunos: ")
alunos.append("Mario")
print("==================================================")
print("Aluno atualizado:", alunos)
print("Total de alunos:", len(alunos))

#atividade 03
numero = [10, 15, 20, 25, 30, 35]
print(numero[0])
print(numero[3])
print(numero[len(numero)-1])
print(len(numero))
numero[1] = "40"
print(numero)

#atividade 04
produto : list[str] = []
produto1 = input("Digite o primeiro produto: ")
produto2 = input("Digite o segundo produto: ")
produto3 = input("Digite o tercero produto: ")
produto.append(produto1),
produto.append(produto2),
produto.append(produto3),

print("\n=======Lista de Compras========")
print("Todos os productos:", produto)
print("Total do producto:", len(produto))
print("Primeiro produto:", produto[0])
print("Ultimo produto:", produto[len(produto)-1])