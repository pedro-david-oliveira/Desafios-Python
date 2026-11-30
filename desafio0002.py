# Desafio 0002:
#   Área: Fundamentos de Programação 
#   Dificuldade: 3/10
#
# Enunciado: 
#   Escreva um algoritmo que leia 5 números inteiros e determine quantos deles são pares.
#
# Exemplo:
#   Entrada: 3 8 12 5 7
#   Saída: Quantidade de números pares: 2

pares = 0

for i in range(5):
    numero = int(input("Digite um número inteiro: "))

    if numero % 2 == 0:
        pares += 1

print("Quantidade de números pares:", pares)