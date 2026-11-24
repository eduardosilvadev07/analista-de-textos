# <<<<<<< HEAD
from constantes import STOPWORDS, PONTUACAO

# LISTAS :
textos_das_redacoes = []
numeroDePalavras = []
numeroDeFrases = []
mediaPalavrasFrases = []
numeroDeCaracteres = []
numeroDeCaracteresSemEspaco = []
palavrasDeCadaRedacao = []


# =======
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

    for pontuacao in PONTUACAO:
        redacao = redacao.replace(pontuacao, "")
    palavras = redacao.lower().split()

    palavrasValidas = []
    for palavra in palavras:
        if palavra not in STOPWORDS:
            palavrasValidas.append(palavra)
    numeroDePalavras = len(palavrasValidas)
    return numeroDePalavras


def contarCaracteres(redacao):
    return len(
        redacao
    )  # conta todos os caracteres de "redacao" (caracteres com espaço)


def conta_caracteres_sem_espacos(redacao):
    return len(
        redacao.replace(" ", "")
    )  # Usa replace (substituir) para trocar o " " por "", ou seja, conta caracteres sem espaço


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


def calculateTheAverageOfTheWords(palavras):
    if not palavras:
        return 0

    totalCharacters = sum(len(palavra) for palavra in palavras)
    average = totalCharacters / len(palavras)

    return round(
        average, 2
    )  # round() arredonda um numero, e o "2" determina 2 casas decimais.


def contarFrases(redacao):
    frases = redacao.split(
        "."
    )  # Usa o split para separar as palavras de redacao com "."
    frasesNovas = []
    for frase in frases:
        if frase != "":
            frasesNovas.append(frase)
    numeroDeFrases = len(frasesNovas)
    return numeroDeFrases


def ler_redacao(nome):
    palavras = []
    # função principal para a leitura das redações;
    redacaoNova = input(f"Digite a sua nova redação de título {nome} : ").lower()
    redacaoNovaLimpo = limpar_texto(
        redacaoNova
    )  # Nessa linha é feita sua limpeza, onde a nova redação

    palavras = redacaoNovaLimpo.split()
    palavrasDeCadaRedacao.append(palavras)

    textos_das_redacoes.append(redacaoNova)
    frequencia_palavras(redacaoNova)

    carac = contarCaracteres(redacaoNova)
    numeroDeCaracteres.append(carac)

    numeroDeCaracteresSemEspaco.append(conta_caracteres_sem_espacos(redacaoNova))

    frases = contarFrases(redacaoNova)
    numeroDeFrases.append(frases)

    palavras = contarPalavras(redacaoNovaLimpo)
    numeroDePalavras.append(palavras)

    b = contarFrases(redacaoNova)
    a = contarPalavras(redacaoNova)
    media = float(a / b)
    mediaPalavrasFrases.append(media)


# >>>>>>> 61cf62b1a45a615e229fba43d63681cea8afe1ce
