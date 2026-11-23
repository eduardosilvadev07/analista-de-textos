# <<<<<<< HEAD
from constantes import STOPWORDS, PONTUACAO

# LISTAS :
textos_das_redacoes = []
numeroDePalavras = []
numeroDeFrases = []
mediaPalavrasFrases = []
numeroDeCaracteres = []
numeroDeCaracteresSemEspaco = []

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
                 
def getTop5Words(frequencia):
    orderedWords = sorted(
        frequencia.items(), #o .items() deixa ver os pares de chave e valor do dicionario (frequencias).
        key=lambda item: (-item[1], item[0]) #key diz ao sorted() qual critério deve ser usado pra ordenar.
    )

    top5 = orderedWords[:5]

    return top5                         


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
    redacaoNovaLimpo = limpar_texto(redacaoNova)
    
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

