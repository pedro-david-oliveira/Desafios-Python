# Desafio 0010:
#   Área: Fundamentos de Programação 
#   Dificuldade: 4/10
#
# Enunciado: 
#   Escreve uma função comecaVogal(palavras) que, dada uma lista de strings, devolve uma nova lista contendo apenas as palavras que começam por uma vogal (a, e, i, o, u), sem distinguir entre letras maiúsculas e minúsculas.
#   A ordem original das palavras deve ser mantida na lista resultante.
#
# Exemplo:
#   Entrada:
#      Lista: ["Amigo", "bola", "Escola", "igreja", "casa", "Ovo", "uva", "Janela"]
#   Saída:
#      Palavras encontradas: ["Amigo", "Escola", "igreja", "Ovo", "uva"]

def comecaVogal(palavras):
    vogais = "aeiou"
    resultado = []

    for palavra in palavras:
        if palavra[0].lower() in vogais:
            resultado.append(palavra)

    return resultado


# Exemplo de utilização
palavras = ["Amigo", "bola", "Escola", "igreja", "casa", "Ovo", "uva", "Janela"]
print(comecaVogal(palavras))