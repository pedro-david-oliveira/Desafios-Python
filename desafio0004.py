# Desafio 0004:
#   Área: Fundamentos de Programação 
#   Dificuldade: 8/10
#
# Enunciado: 
#   Escreva um programa que leia um número inteiro representado em numeração romana e imprima o seu valor correspondente em decimal.
#
# Exemplos:
#   Entrada: XIV
#   Saída: Valor decimal: 14
#   Entrada: MCMXC
#   Saída: Valor decimal: 1990

romano = input("Introduza um número romano: ").upper()

valores = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000
}

total = 0

for i in range(len(romano)):
    valor_atual = valores[romano[i]]

    if i + 1 < len(romano):
        valor_seguinte = valores[romano[i + 1]]

        if valor_atual < valor_seguinte:
            total -= valor_atual
        else:
            total += valor_atual
    else:
        total += valor_atual

print("Valor decimal:", total)