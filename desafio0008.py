# Desafio 0008:
#   Área: Fundamentos de Programação 
#   Dificuldade: 9/10
#
# Enunciado: 
#   Escreva um algoritmo que leia uma lista de números inteiros e encontre todos os pares de elementos cuja soma seja igual a um valor indicado pelo utilizador.
#   O algoritmo deve apresentar os pares encontrados, sem repetir pares na ordem inversa, e indicar quantos pares diferentes existem.
#
# Exemplo:
#   Entrada: 
#      Lista: [2, 7, 4, 5, 3, 6, 8, 1]
#      Valor pretendido: 9
#   Saída:
#      Pares encontrados: (2, 7), (4, 5), (3, 6), (8, 1)
#      Total de pares: 4

numeros = eval(input("Lista de números: "))
valor = int(input("Valor pretendido: "))
pares = []

for i in range(len(numeros)):
    for j in range(i + 1, len(numeros)):
        if numeros[i] + numeros[j] == valor:
            par = tuple(sorted((numeros[i], numeros[j])))

            if par not in pares:
                pares.append(par)

if pares:
    print("Pares encontrados:", end=" ")

    for par in pares:
        print(par, end=" ")

    print("\nTotal de pares:", len(pares))
else:
    print("Não existem pares válidos.")
