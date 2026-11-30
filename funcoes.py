from constantes import STOPWORDS, PONTUACAO
import re
import sys
import time

# LISTAS (compartilhadas entre o terminal e a interface gráfica):
# Todas têm o mesmo tamanho, e a posição i em cada lista corresponde à redação i.
nomes_das_redacoes = []
textos_das_redacoes = []
numeroDePalavras = []
numeroDeFrases = []
mediaPalavrasFrases = []
numeroDeCaracteres = []
numeroDeCaracteresSemEspaco = []
palavrasDeCadaRedacao = []


def limpar_texto(texto):  # João Gabriel
    """Troca a pontuação por espaços e converte o texto para minúsculas."""
    for p in PONTUACAO:
        texto = texto.replace(p, " ")
    return texto.lower()


def frequencia_palavras(texto):  # João Gabriel
    """Conta a frequência de cada palavra, ignorando as stopwords.

    Recebe: texto (str).
    Devolve: dicionário no formato {palavra: contagem}.
    """
    freq = {}

    # Limpa o texto e percorre cada palavra separada por espaços.
    for palavra in limpar_texto(texto).split():
        # Ignora a palavra se ela estiver na lista de stopwords.
        if palavra in STOPWORDS:
            continue

        # Soma 1 à frequência da palavra.
        # Se ela ainda não estiver no dicionário, começa com 0 e soma 1.
        freq[palavra] = freq.get(palavra, 0) + 1

    # Devolve o dicionário com as palavras e suas frequências.
    return freq


def contarPalavras(redacao):
    # Percorre cada sinal de pontuação definido na lista PONTUACAO.
    for pontuacao in PONTUACAO:
        # Remove o sinal de pontuação do texto.
        redacao = redacao.replace(pontuacao, "")

    # Converte o texto para letras minúsculas e separa em palavras.
    palavras = redacao.lower().split()

    # Cria uma lista para guardar as palavras que não são stopwords.
    palavrasValidas = []

    # Percorre as palavras encontradas no texto.
    for palavra in palavras:
        # Adiciona à lista apenas palavras que não estão em STOPWORDS.
        if palavra not in STOPWORDS:
            palavrasValidas.append(palavra)

    # Conta quantas palavras válidas foram encontradas.
    numeroDePalavras = len(palavrasValidas)

    # Devolve a quantidade encontrada.
    return numeroDePalavras


def contarCaracteres(redacao):
    # Conta todos os caracteres da redação, incluindo espaços e quebras de linha.
    return len(redacao)


def conta_caracteres_sem_espacos(redacao):
    # Divide o texto onde houver espaços, quebras de linha ou tabulações
    # e junta as partes sem esses separadores.
    texto_sem_espacos = "".join(redacao.split())

    # Retorna a quantidade de caracteres restantes.
    return len(texto_sem_espacos)


def getTop5Words(frequencia): #Davi
    # Transforma os pares do dicionário em uma lista de tuplas:
    # cada tupla contém uma palavra e sua frequência.
    items = list(frequencia.items())

    # Ordena as palavras pela frequência, da maior para a menor.
    items.sort(key=lambda item: item[1], reverse=True)

    # Seleciona os cinco primeiros itens da lista ordenada.
    top5 = items[:5]

    # Devolve a lista com as cinco palavras mais frequentes.
    return top5


def findTheLongestWord(palavras): #Davi
    # Se a lista estiver vazia, não há palavra mais longa para retornar.
    if not palavras:
        return None

    # Retorna a palavra com mais caracteres.
    # O parâmetro key=len faz a comparação pelo tamanho de cada palavra.
    return max(palavras, key=len)


def calculateTheAverageOfTheWords(totalWords, totalSentences): #Davi
    # Evita divisão por zero caso não existam frases.
    if totalSentences == 0:
        return 0

    # Divide o total de palavras pelo total de frases.
    average = totalWords / totalSentences

    # Arredonda a média para duas casas decimais e devolve o resultado.
    return round(average, 2)


def calcularTamanhoMedioDasPalavras(palavras):
    # Calcula o tamanho médio (em letras) de todas as palavras da redação.
    # Recebe a lista de palavras já sem pontuação (stopwords incluídas).

    # Evita divisão por zero caso a lista esteja vazia.
    if not palavras:
        return 0

    # Soma a quantidade de letras de todas as palavras.
    totalDeLetras = sum(len(palavra) for palavra in palavras)

    # Divide o total de letras pelo número de palavras.
    media = totalDeLetras / len(palavras)

    # Arredonda para duas casas decimais e devolve o resultado.
    return round(media, 2)


def contarFrases(redacao):
    # Divide o texto após sinais de pontuação de fim de frase (. ! ?)
    # quando houver espaço depois deles.
    frases = re.split(r"(?<=[.!?])\s+", redacao.strip())

    # Cria uma lista para guardar apenas os trechos que não estão vazios.
    frasesNovas = []
    for frase in frases:
        if frase != "":
            frasesNovas.append(frase)

    # Conta quantas frases foram encontradas e devolve o total.
    numeroDeFrases = len(frasesNovas)
    return numeroDeFrases


def processar_redacao(texto):
    """Calcula as métricas do texto e guarda os resultados nas listas."""

    # Cria uma versão do texto com pontuação substituída por espaços
    # e letras convertidas para minúsculas.
    textoLimpo = limpar_texto(texto)

    # Guarda o texto original e as palavras do texto limpo nas listas.
    textos_das_redacoes.append(texto)
    palavrasDeCadaRedacao.append(textoLimpo.split())

    # Conta os caracteres com e sem espaços e guarda os resultados.
    numeroDeCaracteres.append(contarCaracteres(texto))
    numeroDeCaracteresSemEspaco.append(conta_caracteres_sem_espacos(texto))

    # Conta as frases e as palavras válidas da redação.
    frases = contarFrases(texto)
    palavras = contarPalavras(textoLimpo)

    # Guarda as contagens nas listas correspondentes.
    numeroDeFrases.append(frases)
    numeroDePalavras.append(palavras)

    # Calcula a média de palavras por frase.
    # Se não houver frases, guarda 0.0 para evitar divisão por zero.
    media = float(palavras / frases) if frases else 0.0
    mediaPalavrasFrases.append(media)


def _ler_pendente():  # Trecho feito com IA
    """Lê o texto que já está esperando no teclado, como o restante de um texto colado."""

    # No Windows, usa o módulo msvcrt para ler os caracteres já enviados ao teclado.
    if sys.platform == "win32":
        import msvcrt

        chars = []

        # Enquanto houver caracteres aguardando, lê um por vez.
        while msvcrt.kbhit():
            chars.append(msvcrt.getwch())

        # Junta os caracteres e padroniza as quebras de linha.
        texto = "".join(chars).replace("\r\n", "\n").replace("\r", "\n")

        # Separa o texto em linhas e devolve a lista.
        return texto.split("\n")

    # Em outros sistemas, usa select para verificar se há linhas disponíveis.
    else:
        import select

        linhas = []

        # Enquanto houver texto disponível na entrada, lê uma linha.
        while select.select([sys.stdin], [], [], 0)[0]:
            linha = sys.stdin.readline()

            # Para de ler se não houver mais conteúdo.
            if not linha:
                break

            # Guarda a linha sem a quebra de linha final.
            linhas.append(linha.rstrip("\n"))

        # Devolve as linhas lidas.
        return linhas


def ler_redacao(nome):  # Trecho corrigido com auxílio de IA (Feito por Eduardo e João Gabriel)
    # Continua pedindo o texto até que uma redação não vazia seja informada.
    while True:
        print(f"Cole a redação de título {nome} e aperte Enter:")

        # Lê a primeira linha digitada.
        linhas = [input()]

        # Aguarda um pouco para permitir que o restante do texto colado chegue.
        time.sleep(0.3)

        # Adiciona as outras linhas que já estiverem aguardando na entrada.
        linhas += _ler_pendente()

        # Junta as linhas em um único texto e remove as quebras de linha
        # que estiverem sobrando no final.
        texto = "\n".join(linhas).rstrip("\n")

        # Aceita o texto se ele não estiver vazio.
        if texto != "":
            break

        # Se o texto estiver vazio, informa o usuário e repete a pergunta.
        print("A redação não pode ficar vazia! Digite ou cole o texto.")

    # Calcula e guarda as métricas da redação.
    processar_redacao(texto)


def adicionar_redacao(nome, texto): #Eduardo
    """Adiciona uma redação recebida pela interface gráfica."""

    # Guarda o nome da redação na lista de nomes.
    nomes_das_redacoes.append(nome)

    # Calcula e guarda as métricas do texto.
    processar_redacao(texto)


def remover_redacao(indice): #Eduardo
    """Remove uma redação de todas as listas, mantendo os dados alinhados."""

    # Remove, na posição indicada, os dados correspondentes à redação.
    nomes_das_redacoes.pop(indice)
    textos_das_redacoes.pop(indice)
    palavrasDeCadaRedacao.pop(indice)
    numeroDePalavras.pop(indice)
    numeroDeFrases.pop(indice)
    mediaPalavrasFrases.pop(indice)
    numeroDeCaracteres.pop(indice)
    numeroDeCaracteresSemEspaco.pop(indice)
