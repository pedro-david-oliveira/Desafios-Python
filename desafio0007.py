# Desafio 0007:
#   Área: Fundamentos de Programação 
#   Dificuldade: 2/10
#
# Enunciado: 
#   Escreva um algoritmo que leia uma quantidade de segundos e apresente o tempo correspondente no formato HH:MM:SS.
#
# Exemplo:
#   Entrada: 3829
#   Saída: 01:03:49

segundos = int(input())

h = segundos // 3600
m = (segundos % 3600) // 60
s = segundos % 60

print("{:02d}:{:02d}:{:02d}".format(h, m, s))