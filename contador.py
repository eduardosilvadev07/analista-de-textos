# Autor: Eduardo Silva (Integrante 2)
PONTUACAO = '.,;:!?…"\'()[]{}-—–/\\“”‘’«»*_#@%&+=<>|~`^'
STOPWORDS = {
    "a", "o", "as", "os", "um", "uma",
    "de", "do", "da", "em", "no", "na",
    "e", "que", "com", "para", "por", "se",
    "não", "mais", "mas", "é", "foi", "ao",
}
assert len(STOPWORDS) == 24  # K = 29 -> (29 % 10) + 15 = 24

def limpar_texto(texto):
    """Troca a pontuação por espaço e converte tudo para minúsculas."""
    for p in PONTUACAO:
        texto = texto.replace(p, ' ')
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

TEXTO_TESTE = """A casa da minha avó fica no bairro Dirceu, em Teresina. Casa grande, com quintal e muitas árvores... Todo domingo, a família se reúne ali!
Você já provou cajuína gelada num dia quente? Eu adoro. A cajuína é uma bebida típica do Piauí, e a minha avó diz que “nenhuma outra é tão boa”.
Na casa dela, a comida é farta e a conversa é longa. Cheguei cedo, ajudei na cozinha e depois fui brincar com os primos.
Quando o sol se põe, a casa fica em silêncio... Será que a saudade vem sempre nessa hora? Talvez venha. Mas a casa continua sendo o meu lugar favorito.""" # mantenha o seu texto aqui

print(frequencia_palavras(TEXTO_TESTE))
print(frequencia_palavras(""))               # {}
print(frequencia_palavras("   "))            # {}
print(frequencia_palavras("Casa casa"))      # {'casa': 2}
print(frequencia_palavras("casa...casa?casa"))  # {'casa': 3}
