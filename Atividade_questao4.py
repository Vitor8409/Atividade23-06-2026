#Questão 4
salario = float(input("Digite seu salário"))

opcao = input("""1. Programador de Sistemas
2. Analista de Sistemas
3. Analista de Banco de Dados
Qual cargo você trabalha? {1 ; 2 ; 3}: """)

if opcao == 1:
  print(f"O seu aumento será de: {salario * 0,30}")
elif opcao == 2:
  print(f"O seu aumento será de: {salario * 0,20}")
elif opcao == 3:
  print(f"O seu aumento será de: {salario * 0,15}")
else:
  print("Cargo inválido!")


#Questão 5
sobrenome = input("Informe o nome do apresentador: ")
if sobrenome == PINHEIRO or sobrenome == ARAÚJO:
  print("Bom Dia Nação")
elif sobrenome == BONNER or sobrenome == VASCONCELOS:
  print("Jornal Brasileiro")
else:
  print("Apresentador desconhecido :/")


#Questão 6
estatura1 = float(input("Digite a primeira estatura: "))
estatura2 = float(input("Digite a segunda estatura: "))
estatura3 = float(input("Digite a terceira estatura: "))

if (estatura1 == estatura2) or (estatura1 == estatura3) or (estatura2 == estatura3):
  print("Há, pelo menos 2 estaturas iguais")
else:
  maior = max(estatura1, estatura2, estatura3)
  print(f"A maior estatura é: {maior}m")


#Questão 7
idade = int(input("Digite sua idade: "))
habitacao = input("Você tem habilitação?: ")

if idade >= 18 and habitacao == sim:
  print("Pode dirigir!")
else:
  print("Você não pode dirigir!")
