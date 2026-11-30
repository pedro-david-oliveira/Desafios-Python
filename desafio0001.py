# Desafio 0001:
#   Área: Fundamentos de Programação 
#   Dificuldade: 6/10
#
# Enunciado: 
#   Escreva um algoritmo que leia 10 números inteiros e determine qual é o maior número de elementos consecutivos em ordem crescente.
#
# Exemplo:
#   Entrada: 3 5 7 2 4 6 8 1 9 10
#   Saída: Maior sequência crescente: 4

maior_seq = 1 
atual_seq = 1

anterior = int(input("Digite o 1º número: "))

for i in range(2, 11): #[2,11[
    numero = int(input(f"Digite o {i}º número: "))

    if numero > anterior:
        atual_seq += 1
    else:
        atual_seq = 1

    if atual_seq > maior_seq:
        maior_seq = atual_seq

    anterior = numero

print("Maior sequência crescente:", maior_seq)