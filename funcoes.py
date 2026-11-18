# <<<<<<< HEAD
from constantes import frequencia_palavras, STOPWORDS, limpar_texto, PONTUACAO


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
    return len(redacao) #conta todos os caracteres de "redacao" (caracteres com espaço)


def conta_caracteres_sem_espacos(redacao):
    return len(redacao.replace(" ", "")) #Usa replace (substituir) para trocar o " " por "", ou seja, conta caracteres sem espaço
                                          


def contarFrases(redacao):
    frases = redacao.split(".") #Usa o split para separar as palavras de redacao com "."
    frasesNovas = []
    for frase in frases:
        if frase != "":
            frasesNovas.append(frase)
    numeroDeFrases = len(frasesNovas)
    return numeroDeFrases


def ler_redacao(nome):
    redacaoNova = input(f"Digite a sua nova redação de título {nome} : ").lower()
    limpar_texto(redacaoNova)
    frequencia_palavras(redacaoNova)
    numeroDeCaracteres.append(contarCaracteres(redacaoNova))
    numeroDeCaracteresSemEspaco.append(conta_caracteres_sem_espacos(redacaoNova))
    numeroDeFrases.append(contarFrases(redacaoNova))
    b = contarFrases(redacaoNova)
    a = contarPalavras(redacaoNova)
    media = float(a / b)
    mediaPalavrasFrases.append(media)


# >>>>>>> 61cf62b1a45a615e229fba43d63681cea8afe1ce

# LISTAS :
numeroDePalavras = []
numeroDeFrases = []
mediaPalavrasFrases = []
numeroDeCaracteres = []
numeroDeCaracteresSemEspaco = []
