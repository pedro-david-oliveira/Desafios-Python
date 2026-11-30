# Desafio 0005:
#   Área: Programação Orientada a Objetos
#   Dificuldade: 4/10
#
# Enunciado: 
#   Crie uma classe Jogador com os atributos nome e pontos e um método adicionar_pontos().
#   O programa deve pedir o nome e a pontuação de 3 jogadores, criar os respetivos objetos e determinar qual tem a maior pontuação.
#   No final, apresenta o nome e a pontuação do jogador com mais pontos.
#
# Exemplo:
#   Entrada:
    #   Nome: João
    #   Pontos: 120
    #   Nome: Ana
    #   Pontos: 180
    #   Nome: André
    #   Pontos: 90
#   Saída:
    #   Jogador com mais pontos: Ana
    #   Pontuação: 180

class Jogador:
    def __init__(self, nome):
        self.nome = nome
        self.pontos = 0

    def adicionar_pontos(self, pontos):
        self.pontos += pontos


jogadores = []

for i in range(3):
    nome = input("Nome: ")
    pontos = int(input("Pontos: "))

    jogador = Jogador(nome)
    jogador.adicionar_pontos(pontos)

    jogadores.append(jogador)


maior = jogadores[0]

for jogador in jogadores:
    if jogador.pontos > maior.pontos:
        maior = jogador


print("Jogador com mais pontos:", maior.nome)
print("Pontuação:", maior.pontos)