import pandas as pd
import string as str
from constantes import frequencia_palavras, STOPWORDS, limpar_texto, PONTUACAO


def contarFrases(redacao):
    frases = redacao.split(".")
    frasesNovas = []
    for frase in frases:
        if frase != "":
            frasesNovas.append(frase)
    numeroDeFrases = len(frasesNovas)
    return numeroDeFrases


def contarPalavras(redacao):
    palavrasInvalidas = ["a", "o", "de", "das", "-", ",", "ele", "ela", "e"]

    for pontuacao in str.punctuation:
        # str.punctuation = faz parte da biblioteca string, e tem o valor : !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
        # Criamos uma variável pontuacao que seguirá por toda string punctuation
        redacao = redacao.replace(pontuacao, "")
        # Como funciona esse código : o .replace() serve para removermos um primeiro elemento por outro
        # Aqui estamos removendo a pontuação por "".
    palavras = redacao.lower().split()

    palavrasValidas = []
    for palavra in palavras:
        if palavra not in palavrasInvalidas:
            palavrasValidas.append(palavra)
    numeroDePalavras = len(palavrasValidas)
    return numeroDePalavras


n = int(input("Digite o número de redações que você vai inserir: "))
redacoes = []
numeroDePalavras = []
numeroDeFrases = []
mediaPalavrasFrases = []
for i in range(n):
    nome = input(f"Digite o nome da redação {i + 1}: ")
    redacoes.append(nome + "|")


for i in redacoes:
    redacao = input(f"Digite a redação de título {i} : ").lower()
    a = contarPalavras(redacao)
    numeroDePalavras.append(a)
    b = contarFrases(redacao)
    numeroDeFrases.append(b)
    media = float(a / b)
    mediaPalavrasFrases.append(media)

mediaPalavrasFrases = [round(numero, 2) for numero in mediaPalavrasFrases]

tabela = pd.DataFrame(
    {
        "| n° palavras |": numeroDePalavras,
        " n° frases |": numeroDeFrases,
        " média de palavras/frase |": mediaPalavrasFrases,
    },
    index=redacoes,
)
print("\n")
display(tabela)
