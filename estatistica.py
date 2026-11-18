def getTop5Words(frequencias):
    orderedWords = sorted(
        frequencias.items(), #o .items() deixa ver os pares de chave e valor do dicionario (frequencias).
        key=lambda item: (-item[1], item[0]) #key diz ao sorted() qual critério deve ser usado pra ordenar.
    )

    top5 = orderedWords[:5]

    return top5
resultado = getTop5Words(frequencias)
print(resultado)

def findTheLongestWord(palavras):
    if not palavras:
        return None

    longestWord = max(palavras, key=len) #key informa qual caracteristica deve ser utilizada para comparação entre os elementos.

    return longestWord
resultado1 = findTheLongestWord(palavras)
print(resultado1)

def calculateTheAverageOfTheWords(palavras):
    if not palavras:
        return 0

    totalCharacters = 0 

    for palavra in palavras:
        totalCharacters += len(palavra) #adiciona a quantidade de caracteres de cada palavra percorrida pelo for na variavel.

    average = totalCharacters / len(palavras)

    return round(average, 2) #round() arredonda um numero, e o "2" determina 2 casas decimais.