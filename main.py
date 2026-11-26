# 1- imports
from funcoes import *
import pandas as pd
import contador as c
from constantes import STOPWORDS, PONTUACAO

"""Este é o bloco responsável por dar inicio ao programa, ele pede para voce inserir quantas redações deseja;
O total é guardado e no loop for, o usuário irá inserir a 1º redação(tendo contagem para cada uma, i +1) e nome entra na lista de redações
em ultimo, append adiciona um objeto ao final da lista, e por último é chamado uma função criada para ler e mostrar a redação.
"""
n = int(input("Digite o número de redações que você vai inserir: "))
redacoes = []

for i in range(n):
    nome = input(f"Digite o nome da redação {i + 1}: ")
    redacoes.append(nome)

for i in redacoes:
    ler_redacao(i)

# Menu feito com while true e match case para manter o menu visível para o usuário até ele digitar 0(saída do programa).
while True:
    print("""
    1 -> Tabela de comparação;
    2 -> Estatística;
    3 -> Remover redação do sistema;
    4 -> Adicionar nova redação;
    0 -> Sair do menu!
    """)
    opcao = int(
        input("Qual opção você deseja ? ")
    )  #  Pede a opção, de 0 a 4, sendo 0 a saída.

    match opcao:
        # Tabela de comparação:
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
            # Estatística
            print("|======== Estatísticas ========|")
            print("\nRedações disponíveis:")
            for i, redacao in enumerate(redacoes):
                print(f"{i + 1} -> {redacao}")

            escolha = int(input("\nQual redação deseja analisar? "))

            if escolha < 1 or escolha > len(redacoes):
                print("Número de redação inválido!")
                continue

            textoEscolhido = textos_das_redacoes[escolha - 1]
            palavras = palavrasDeCadaRedacao[escolha - 1]
            
            while True:
                print("""
                1 -> 5 palavras mis frequentes
                2 -> Encontrar a palavra mais longa
                3 -> Calcular tamanho médio das palavras
                0 -> Voltar ao menu principal
                """)

                opcaoEstatistica = int(input("Escolha uma opção: "))
                #Lista com as palavras de cada redação = palavrasDeCadaRedacao, são listas com palavras dentro dessa lista, palavrasDeCadaRedacao[0] corresponde a todas as palavras da redação de índice 0
                match opcaoEstatistica:
                    case 1:
                        frequencia = frequencia_palavras(
                            textos_das_redacoes[escolha - 1]
                        )

                        resultado = getTop5Words(frequencia)

                        print("\n5 palavras mais frequentes:")
                        for palavra, quantidade in resultado:
                            print(f"{palavra}: {quantidade} vezes")
                    case 2:
                        resultado = findTheLongestWord(palavras)
                        print(f"\nPalavra mais longa: {resultado}")
                    case 3:
                        resultado = calculateTheAverageOfTheWords(palavras)
                        print(f"\nTamanho médio: {resultado} caracteres")
                    case 0:
                        print("Voltando ao menu principal...")
                    case _:
                        print("Opção Inválida")
        case 3:
            # Remover redação;
            """
            Aqui o usuário vai conseguir remover quaisquer redação do tabela, por meio da função pré definida pop do python.
            """
            while True:
                contador = 1
                print("Remover redação do sistema")

                for i in redacoes:
                    print(f"{contador}- {i}")
                    contador += 1
                print("\n")
                escolha = int(input("Qual redação você quer remover ? "))
                if escolha > contador or escolha < 1:
                    # A lógica desse if é a seguinte : O contador sempre vai ser maior que 1, e a escolha não pode ser maior que ele, logo, a escolha não pode nem ser maior que
                    # o contador e não pode ser menor do que um, logo é uma opção inválida.
                    print("\n")
                    print(
                        "Número de redação inválido!"
                    )  # E então mostra a mensagem de erro
                    print("\n")
                    continue  # E volta para o início do while

                # Busca do índice para ser removido no pop
                escolha -= 1  # Colocamos a escolha do usuário sendo subtraída um, a fim de corresponder ao indíce da redação
                indice = 0  # E o indice começa com 0
                for i in redacoes:
                    # Nesse if, fazemos a busca de quando a escolha ficará igual ao índice, confirmando qual redação será removida.
                    if indice == escolha:
                        #Quando é descoberto qual indice é esolhido e qual redação ele corresponde temos a atribuição desse valor a variável remover.
                        remover = indice 
                    indice += 1  # A cada loop é somado 1 ao indice.

                print("\n")
                print(f"Redação de nome : {redacoes[remover]} \n Removida com sucesso!")
                print("\n")
                redacoes.pop(remover)
                # pop(), por meio do índice que foi descoberto a gente faz o pop, removendo o elemento de cada lista correspondente a aquela redação que corresponda a variável remover.
                numeroDePalavras.pop(remover)
                numeroDeFrases.pop(remover)
                mediaPalavrasFrases.pop(remover)
                textos_das_redacoes.pop(remover)
                break

        case 4:
            # Adicionar nova redação;
            # Nesse caso temos a possibilidade do usuário adicionar uma nova redação para análise, automáticamente a redação adicionada é colocada na tabela principal;

            print("Adicionar nova redação: ")
            novaRedação = input(
                "Qual o nome da nova redação ? "
            ).lower()  # Aqui o usuário digita o nome da nova redação.
            redacoes.append(
                novaRedação
            )  # Logo após é adicionada o nome da nova redação a lista com os nomes das redações digitadas no início por meio do appen()
            ler_redacao(novaRedação)
            print("\n")
            print(f"A nova redação  {novaRedação} foi adicionada ao sistema!!")

        case 5:
            #
            print("Mostrar a palavra mais longa de todas as redações")
        case 6:
            #
            print("Tamanho médio das palavras.")
            ler_redacao()
            print('')
            print(f'')
        case 0:
            #
            print("Menu encerrado.")
            break

        case _:
            print("Opção não existe")
            continue
