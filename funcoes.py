from constantes import STOPWORDS, PONTUACAO
import re
import sys
import time

# LISTAS (compartilhadas entre o terminal e a interface gráfica):
# todas têm o mesmo tamanho e a posição i de cada lista pertence à redação i.
nomes_das_redacoes = []
textos_das_redacoes = []
numeroDePalavras = []
numeroDeFrases = []
mediaPalavrasFrases = []
numeroDeCaracteres = []
numeroDeCaracteresSemEspaco = []
palavrasDeCadaRedacao = []


def limpar_texto(texto):
    """Troca a pontuação por espaço e converte tudo para minúsculas."""
    for p in PONTUACAO:
        texto = texto.replace(p, " ")
    return texto.lower()


def frequencia_palavras(texto):
    """Conta a frequência de cada palavra do texto, ignorando as stopwords.

    Recebe: texto (str).
    Devolve: dicionário {palavra: contagem}.
    """
    freq = {}
    for palavra in limpar_texto(texto).split():
        if palavra in STOPWORDS:
            continue
        freq[palavra] = freq.get(palavra, 0) + 1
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
    return len(
        redacao
    )  # conta todos os caracteres de "redacao" (caracteres com espaço)


def conta_caracteres_sem_espacos(redacao):
    # Divide o texto onde houver espaços, quebras de linha ou tabulações
    # e junta as partes sem separadores.
    texto_sem_espacos = "".join(redacao.split())

    # Retorna a quantidade de caracteres restantes.
    return len(texto_sem_espacos)


def getTop5Words(frequencia):
    items = list(frequencia.items())
    items.sort(key=lambda item: item[1], reverse=True)

    top5 = items[:5]

    return top5


def findTheLongestWord(palavras):
    if not palavras:
        return None

    return max(
        palavras, key=len
    )  # key informa qual caracteristica deve ser utilizada para comparação entre os elementos.


def calculateTheAverageOfTheWords(totalWords, totalSentences):

    if totalSentences == 0:
        return 0

    average = totalWords / totalSentences

    return round(average, 2)  # round() arredonda um numero, e o "2" determina 2 casas decimais.


def contarFrases(redacao):
    frases = re.split(
        r"(?<=[.!?])\s+", redacao.strip()
    )  # Usa o split para separar as palavras de redacao com "."
    frasesNovas = []
    for frase in frases:
        if frase != "":
            frasesNovas.append(frase)
    numeroDeFrases = len(frasesNovas)
    return numeroDeFrases


def processar_redacao(texto):
    """Calcula todas as métricas do texto e guarda nas listas (sem guardar o nome).

    É a parte comum entre o terminal (ler_redacao) e a interface gráfica
    (adicionar_redacao).
    """
    textoLimpo = limpar_texto(texto)

    textos_das_redacoes.append(texto)
    palavrasDeCadaRedacao.append(textoLimpo.split())

    numeroDeCaracteres.append(contarCaracteres(texto))
    numeroDeCaracteresSemEspaco.append(conta_caracteres_sem_espacos(texto))

    frases = contarFrases(texto)
    palavras = contarPalavras(textoLimpo)
    numeroDeFrases.append(frases)
    numeroDePalavras.append(palavras)

    # Evita divisão por zero quando o texto não tem nenhuma frase
    media = float(palavras / frases) if frases else 0.0
    mediaPalavrasFrases.append(media)


def _ler_pendente():  # Trecho feito com IA
    """Lê o que já está esperando no teclado (o resto do texto colado)."""
    if sys.platform == "win32":
        import msvcrt

        chars = []
        while msvcrt.kbhit():
            chars.append(msvcrt.getwch())
        texto = "".join(chars).replace("\r\n", "\n").replace("\r", "\n")
        return texto.split("\n")
    else:
        import select

        linhas = []
        while select.select([sys.stdin], [], [], 0)[0]:
            linha = sys.stdin.readline()
            if not linha:
                break
            linhas.append(linha.rstrip("\n"))
        return linhas


def ler_redacao(nome):  # Trecho corrijido com auxilio de IA
    while True:
        print(f"Cole a redação de título {nome} e aperte Enter:")
        linhas = [input()]
        time.sleep(0.3)  # dá tempo de o resto do texto colado chegar
        linhas += _ler_pendente()
        # Guarda o texto exatamente como foi digitado (espaços também contam
        # como caracteres); só tira as quebras de linha que sobram no final.
        texto = "\n".join(linhas).rstrip("\n")
        # Não aceita redação vazia (senão todas as contagens ficam 0)
        if texto != "":
            break
        print("A redação não pode ficar vazia! Digite ou cole o texto.")
    processar_redacao(texto)


def adicionar_redacao(nome, texto):
    """Versão da interface gráfica: recebe nome e texto prontos."""
    nomes_das_redacoes.append(nome)
    processar_redacao(texto)


def remover_redacao(indice):
    """Remove a redação de todas as listas de uma vez, mantendo-as alinhadas."""
    nomes_das_redacoes.pop(indice)
    textos_das_redacoes.pop(indice)
    palavrasDeCadaRedacao.pop(indice)
    numeroDePalavras.pop(indice)
    numeroDeFrases.pop(indice)
    mediaPalavrasFrases.pop(indice)
    numeroDeCaracteres.pop(indice)
    numeroDeCaracteresSemEspaco.pop(indice)
