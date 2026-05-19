# EXERCICIO 1
# Mostrar números pares e Impares de 0 a 100

for numero in range(101):
    if numero % 2 == 0:
        print(f"{numero} é par")
    else:
        print(f"{numero} é ímpar")

# EXERCICIO 2
# Ler trEs números e mostrar o maior e o menor

numeros = []

for i in range(3):
    numero = float(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)

print("Maior número:", max(numeros))
print("Menor número:", min(numeros))

# EXERCICIO 3
# Imprimir o nome em formato de escada

nome = input("Digite um nome: ")

for i in range(1, len(nome) + 1):
    print(nome[:i])

# EXERCICIO 4
# Série de Fibonacci até o n-ésimo termo

n = int(input("Quantos termos da sequência de Fibonacci deseja gerar? "))

a = 1
b = 1

if n >= 1:
    print(a, end=" ")
if n >= 2:
    print(b, end=" ")

for i in range(3, n + 1):
    c = a + b
    print(c, end=" ")
    a = b
    b = c

print()

# EXERCICIO 5
# Validação de dados

# Nome
while True:
    nome = input("Digite seu nome: ")
    if len(nome) > 3:
        break
    print("Nome deve ter mais de 3 caracteres.")

# Idade
while True:
    idade = int(input("Digite sua idade: "))
    if 0 <= idade <= 150:
        break
    print("Idade deve estar entre 0 e 150.")

# Salario
while True:
    salario = float(input("Digite seu salário: "))
    if salario > 0:
        break
    print("Salário deve ser maior que zero.")

# Sexo
while True:
    sexo = input("Digite seu sexo (f/m): ").lower()
    if sexo in ['f', 'm']:
        break
    print("Sexo deve ser 'f' ou 'm'.")

# Estado Civil
while True:
    estado_civil = input("Digite seu estado civil (s/c/v/d): ").lower()
    if estado_civil in ['s', 'c', 'v', 'd']:
        break
    print("Estado civil deve ser 's', 'c', 'v' ou 'd'.")

print("Dados cadastrados com sucesso!")

# EXERCiCIO 6
# Verificar se um numero é primo

numero = int(input("Digite um número inteiro: "))

if numero < 2:
    print("Não é primo.")
else:
    primo = True
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break

    if primo:
        print("É primo.")
    else:
        print("Não é primo.")

# EXERCiCIO 7
# Calculo do fatorial

numero = int(input("Digite um número inteiro: "))

fatorial = 1

for i in range(1, numero + 1):
    fatorial *= i

print(f"{numero}! = {fatorial}")

# EXERCiCIO 8
# Operações com lista

L = [5, 7, 2, 9, 4, 1, 3]

print("Tamanho da lista:", len(L))
print("Maior valor:", max(L))
print("Menor valor:", min(L))
print("Soma dos elementos:", sum(L))
print("Ordem crescente:", sorted(L))
print("Ordem decrescente:", sorted(L, reverse=True))

# EXERCiCIO 9
# Exemplo de dicionario
# (Substitua pelos dados da tabela anexada)

pessoa = {
    "nome": "João",
    "idade": 25,
    "cidade": "São Paulo",
    "profissao": "Programador"
}

print(pessoa)

# EXERCiCIO 10
# Solicitar senha até acertar

senha_correta = "676767"
senha = ""

while senha != senha_correta:
    senha = input("Digite a senha: ")

print("Acesso liberado")

# EXERCiCIO 11
# Tabuada de 1 a 10

numero = int(input("Digite um número de 1 a 10: "))

if 1 <= numero <= 10:
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")
else:
    print("Número inválido.")
