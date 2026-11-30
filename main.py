# 1- imports
from funcoes import *
import re
import pandas as pd
import contador as c
from interface import abrir_interface
from funcoes import frequencia_palavras, limpar_texto
from constantes import STOPWORDS, PONTUACAO

"""Este é o bloco responsável por dar inicio ao programa, ele pede para voce inserir quantas redações deseja;
O total é guardado e no loop for, o usuário irá inserir a 1º redação(tendo contagem para cada uma, i +1) e nome entra na lista de redações
em ultimo, append adiciona um objeto ao final da lista, e por último é chamado uma função criada para ler e mostrar a redação.
"""
while True:
    try:
        n = int(input("Digite o número de redações que você vai inserir: "))
        break
    except ValueError:
        print("Opção inválida! Digite um número.")

# "redacoes" é a MESMA lista de nomes usada pela interface gráfica (nomes_das_redacoes),
# por isso o que for adicionado/removido aqui aparece na janela e vice-versa.
redacoes = nomes_das_redacoes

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
    5 -> Abrir interface gráfica (janela tkinter);
    0 -> Sair do menu!
    """)
    try:
        opcao = int(
            input("Qual opção você deseja ? ")
        )  #  Pede a opção, de 0 a 5, sendo 0 a saída.
    except ValueError:
        print("Opção inválida! Digite um número.")
        continue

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

            try:
                escolha = int(input("\nQual redação deseja analisar? "))
            except ValueError:
                print("Opção inválida! Digite um número.")
                continue

            if escolha < 1 or escolha > len(redacoes):
                print("Número de redação inválido!")
                continue

            textoEscolhido = textos_das_redacoes[escolha - 1]
            palavras = palavrasDeCadaRedacao[escolha - 1]

            while True:
                print("""
                1 -> 5 palavras mais frequentes
                2 -> Encontrar a palavra mais longa
                3 -> Calcular média (palavras/frase)
                4 -> Tamanho médio das palavras
                0 -> Voltar ao menu principal
                """)

                try:
                    opcaoEstatistica = int(input("Escolha uma opção: "))
                except ValueError:
                    print("Opção inválida! Digite um número.")
                    continue
                # Lista com as palavras de cada redação = palavrasDeCadaRedacao, são listas com palavras dentro dessa lista, palavrasDeCadaRedacao[0] corresponde a todas as palavras da redação de índice 0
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
                        resultado = calculateTheAverageOfTheWords(
                            numeroDePalavras[escolha - 1], numeroDeFrases[escolha - 1]
                        )
                        print(f"\nMédia de palavras por frase: {resultado}")
                    case 4:
                        resultado = calcularTamanhoMedioDasPalavras(palavras)
                        print(
                            f"\nTamanho médio das palavras da redação {redacoes[escolha - 1]}: {resultado} letras"
                        )
                    case 0:
                        print("Voltando ao menu principal...")
                        break
                    case _:
                        print("Opção Inválida")
        case 3:
            # Remover redação;
            """
            Aqui o usuário vai conseguir remover quaisquer redação do tabela, por meio da função remover_redacao (que usa o pop do python em todas as listas).
            """
            if len(redacoes) == 0:
                print("Não há redação para remover.")
                continue

            while True:
                contador = 1
                print("Remover redação do sistema")

                for i in redacoes:
                    print(f"{contador}- {i}")
                    contador += 1
                print("\n")
                try:
                    escolha = int(input("Qual redação você quer remover ? "))
                except ValueError:
                    print("Opção inválida! Digite um número.")
                    continue
                if escolha >= contador or escolha < 1:
                    # A lógica desse if é a seguinte : depois do for, o contador vale (quantidade de redações + 1),
                    # então a escolha precisa ser menor que o contador e não pode ser menor do que um, senão é uma opção inválida.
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
                        # Quando é descoberto qual indice é esolhido e qual redação ele corresponde temos a atribuição desse valor a variável remover.
                        remover = indice
                    indice += 1  # A cada loop é somado 1 ao indice.

                print("\n")
                print(f"Redação de nome : {redacoes[remover]} \n Removida com sucesso!")
                print("\n")
                # remover_redacao() faz o pop em TODAS as listas (nome, texto, palavras, contagens...),
                # assim nenhuma lista fica desalinhada depois da remoção.
                remover_redacao(remover)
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
            # Abrir a interface gráfica (tkinter);
            # A janela usa as mesmas listas do terminal. O menu fica pausado até a janela ser fechada.
            print("Abrindo a interface gráfica... feche a janela para voltar ao menu.")
            abrir_interface()

        case 0:
            # O programa encerra quando o usuário digita zero(O loop While é quebrado)
            print("Menu encerrado.")
            break

        case (
            _
        ):  # Esse case so exsite quando o usuário coloca uma opção que não existe no menu, por exemplo 8.
            print("Opção não existe")
            continue
