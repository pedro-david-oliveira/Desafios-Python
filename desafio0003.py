# Desafio 0003:
#   Área: Fundamentos de Programação 
#   Dificuldade: 5/10
#
# Enunciado: 
#   Escreva um algoritmo que leia números inteiros até que seja introduzido o número 0. No final, determine a média dos números introduzidos.
#
# Exemplo:
#   Entrada: 5 8 2 4 1 0
#   Saída: Média: 4

soma = 0
quantidade = 0

num = int(input("Introduza um número: "))

while num != 0:
    soma += num
    quantidade += 1

    num = int(input("Introduza um número: "))

media = soma / quantidade
print("Média:", media)