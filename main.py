# 1- imports
from funcoes import *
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
    print("""
    1 -> Tabela de comparação;
    2 -> 5 Palavras mais frequentes de cada texto;
    3 -> Remover redação do sistema;
    4 -> Adicionar nova redação;
    5 -> Mostrar a palavra mais longa de todas as redações ;
    6 -> Tamanho médio das palavras;
    0 -> Sair do menu!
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
            print(tabela)
            
        case 2:
            print("Textos disponíveis para análise: ")
            contador = 1
            for i in redacoes:
                print(f'{contador}- {i}')
                contador += 1
            redacao_freq = input("Digie o nome da redação para análise : ")
            indice = 0
            for red in redacoes:
                if redacao_freq == red:
                    texto = textos_das_redacoes[indice]
                    frequencia_das_palavras = frequencia_palavras(texto)
        
            indice += 1
           

        case 3:
            while True:
                contador = 1
                print("Remover redação do sistema")
                
                for i in redacoes:
                    print(f'{contador}- {i}')
                    contador += 1
                print('\n')
                escolha = int(input("Qual redação você quer remover ? "))
                if escolha > contador or escolha < 1:
                    print('\n')
                    print("Número de redação inválido!")
                    print('\n')
                    continue
                escolha -= 1
                indice = 0
                for i in redacoes:
                    if indice == escolha:
                        remover = indice
                    indice +=1
                
                print("\n")
                print(f'Redação de nome : {redacoes[remover]} \n Removida com sucesso!')
                redacoes.pop(remover)
                numeroDePalavras.pop(remover)
                numeroDeFrases.pop(remover)
                mediaPalavrasFrases.pop(remover)
                break
            
            
        case 4:
            print("Adicionar nova redação: ")
            novaRedação = input("Qual o nome da nova redação ? ").lower()
            redacoes.append(novaRedação)
            ler_redacao(novaRedação)
            print('\n')
            print(f'A nova redação  {novaRedação} foi adicionada ao sistema!!')

        case 5:
            print("Mostrar a palavra mais longa de todas as redações")
           
        case 6:
            print("Tamanho médio das palavras.")
        case 0:
            print("Menu encerrado.")
            break
        case _:
            print("Opção não existe")