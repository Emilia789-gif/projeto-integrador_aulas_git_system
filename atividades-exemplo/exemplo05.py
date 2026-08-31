nome = input("Digite do nome:")
salario = float(input("Digite do salario funcionario:"))
valor = float(input("Digito do valor do bônus:"))
final = (salario + valor) 
print("Salario final:", final)

#exemplo 02
nome = input("Nome do aluno:")
idade = int(input("Sua idade:"))
curso = input("Sua curso:")
print("----------Cadastro do Aluno---------")
print("Nome:", nome)
print("Idade:", idade)
print("Curso:", curso)

#exemplo 03
nome = input("Nome do aluno:")
nota1 = float(input("Semestre 01:"))
nota2 = float(input("Semestre 02:"))
nota3 = float(input("Semestre 03:"))
media = (nota1 + nota2 + nota3) / 3
print("Nota final:", media)

#exemplo 04
print("---------Conversor de Temperatura--------")
celsius = float(input("temperatura celsius: "))

fahrenheit = celsius*1.8+32
print("Fahrenheit:", fahrenheit)

#exemplo 05
nome = input("Nome do produto: ")
preco = float(input("Preço: "))
quantidade = int(input("Quantidade: "))
total = (preco * quantidade)
print("Nome do produto:", nome)
print("Total sua compra:", total)

#exemplo 06
nome = input("Nome do funcionario: ")
salario = float(input("Salario base: "))
horas_extras = float(input("Valor de horas extras: "))
desconto = float(input("Valor de desconto: "))
salario_final = salario + horas_extras - desconto
print("Total:", salario_final)
