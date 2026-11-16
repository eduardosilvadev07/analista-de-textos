def contarCaracteres(redacao):
    return len(redacao)

def conta_caracteres_sem_espacos(redacao):
    return len(redacao.replace(" ", ""))


def contarFrases(redacao):
    frases = redacao.split(".")
    frasesNovas = []
    for frase in frases:
        if frase != "":
            frasesNovas.append(frase)
    numeroDeFrases = len(frasesNovas)
    return numeroDeFrases
