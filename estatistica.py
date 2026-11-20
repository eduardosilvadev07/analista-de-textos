from funcoes import frequencia_palavras, limpar_texto

#TEXTO TESTE
texto = ("Python é divertido e Python é útil para aprender programação. " 
"Dados ajudam a encontrar padrões e Python ajuda a analisar dados. " 
"Aprende programação é divertido e permite resolver problemas.")

palavras = limpar_texto(texto).split()
frequencia = frequencia_palavras(texto)

def getTop5Words(frequencia):
    orderedWords = sorted(
        frequencia.items(), #o .items() deixa ver os pares de chave e valor do dicionario (frequencias).
        key=lambda item: (-item[1], item[0]) #key diz ao sorted() qual critério deve ser usado pra ordenar.
    )

    top5 = orderedWords[:5]

    return top5
resultado = getTop5Words(frequencia)
print(resultado)

def findTheLongestWord(palavras):
    if not palavras:
        return None

    return max(palavras, key=len) #key informa qual caracteristica deve ser utilizada para comparação entre os elementos.
resultado1 = findTheLongestWord(palavras)
print(resultado1)

def calculateTheAverageOfTheWords(palavras):
    if not palavras:
        return 0

    totalCharacters = sum(len(palavra) for palavra in palavras)
    average = totalCharacters / len(palavras)

    return round(average, 2) #round() arredonda um numero, e o "2" determina 2 casas decimais.
resultado2 = calculateTheAverageOfTheWords(palavras)
print(resultado2)