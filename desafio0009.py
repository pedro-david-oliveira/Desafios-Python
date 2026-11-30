# Desafio 0009:
#   Área: Fundamentos de Programação 
#   Dificuldade: 4/10
#
# Enunciado: 
#   Escreva uma função contaParesImpares(lista) que, dada uma lista de números inteiros, separe os números pares dos números ímpares.
#   A função deve devolver duas listas: uma contendo todos os números pares e outra contendo todos os números ímpares, mantendo a ordem original dos elementos.
#
# Exemplo:
#   Entrada:
#      Lista: [2, 7, 4, 5, 3, 6, 8, 1]
#   Saída:
#      Números pares: [2, 4, 6, 8]
#      Números ímpares: [7, 5, 3, 1]

def contaParesImpares(lista):
    pares = []
    impares = []

    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)
        else:
            impares.append(numero)

    return pares, impares



numeros = [2, 7, 4, 5, 3, 6, 8, 1]
pares, impares = contaParesImpares(numeros)
print("Números pares:", pares)
print("Números ímpares:", impares)
