# 1- imports
from funcoes import frequencia_palavras, limpar_texto
import pandas as pd
import contador as c
from constantes import STOPWORDS, PONTUACAO

n = int(input("Digite o número de redações que você vai inserir: "))
redacoes = []

for i in range(n):
    nome = input(f"Digite o nome da redação {i + 1}: ")
    redacoes.append(nome)

for i in redacoes:
    ler_redacao(i)

while True:
    opcao = int(input("Qual opção você deseja ? "))

    print("""
    1 -> Tabela de comparação;
    2 -> 5 Palavras mais frequentes de cada texto;
    3 -> Remover redação do sistema;
    4 -> Adicionar nova redação;
    5 -> Mostrar a palavra mais longa de todas as redações ;
    6 -> Tamanho médio das palavras;
    """)
    opcao = int(input("Qual opção você deseja ? "))

    match opcao:
        case 1:
            print("Tabela de comparação;")
            tabela = pd.DataFrame(
                {
                    " n° palavras ": numeroDePalavras,
                    " n° frases ": numeroDeFrases,
                    " média de palavras/frase ": mediaPalavrasFrases,
                },
                index=redacoes,
            )
            print("\n")
            display(tabela)

        case 2:
            print("5 Palavras mais frequentes de cada texto")

        case 3:
            print("Remover redação do sistema")

        case 4:
            print("Adicionar nova redação: ")
            novaRedação = input("Qual o nome da nova redação ? ").lower()
            redacoes.append(novaRedação)
            ler_redacao()

        case 5:
            print("Menu encerrado.")
            break
        case 6:
            print(" ")
        case _:
            print("Opção não existe")


# 2- quantas redações e quais
