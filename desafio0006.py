# Desafio 0006:
#   Área: Fundamentos de Programação 
#   Dificuldade: 6/10
#
# Enunciado: 
#   Escreva um algoritmo que leia uma frase e determine qual é a letra que aparece mais vezes, ignorando espaços e diferenças entre maiúsculas e minúsculas.
#
# Exemplo:
#   Entrada: O rato roeu a roupa
#   Saída: Letra mais frequente: o (4 vezes)

frase = input("Frase: ").lower()

maior_letra = ""
maior_quantidade = 0

for letra in frase:
    if letra == " ":
        continue

    quantidade = 0

    for outra_letra in frase:
        if letra == outra_letra:
            quantidade += 1

    if quantidade > maior_quantidade:
        maior_quantidade = quantidade
        maior_letra = letra

print("Letra mais frequente:", maior_letra)
print("Quantidade:", maior_quantidade)