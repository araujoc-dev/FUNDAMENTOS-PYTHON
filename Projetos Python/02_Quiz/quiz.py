# PROJETO 2 — QUIZ DE CONHECIMENTOS
# Conteúdos: listas, tuplas, for, if/elif/else, while, random e contadores.

from random import shuffle

perguntas = [
    ("Qual funcao mostra uma mensagem na tela?", ("input", "print", "int"), 2),
    ("Qual estrutura usamos para repetir enquanto uma condicao for verdadeira?", ("if", "while", "str"), 2),
    ("Qual tipo representa verdadeiro ou falso?", ("int", "float", "bool"), 3),
    ("Qual metodo adiciona um item ao final de uma lista?", ("append", "sort", "len"), 1),
    ("Qual estrutura permite guardar pares de chave e valor?", ("tupla", "dicionario", "string"), 2),
    ("Qual modulo pode gerar numeros aleatorios?", ("math", "random", "datetime"), 2),
    ("Qual operador verifica igualdade?", ("=", "==", "!="), 2),
    ("Qual funcao converte um valor para numero inteiro?", ("int", "str", "float"), 1)
]

ordem = list(range(len(perguntas)))
shuffle(ordem)

pontos = 0
respondidas = 0

print("=" * 40)
print("             QUIZ PYTHON")
print("=" * 40)
print("Responda digitando 1, 2 ou 3.")
print("Cada resposta correta vale 1 ponto.")

for indice in ordem:
    pergunta = perguntas[indice]
    print("\n" + pergunta[0])
    print("1 -", pergunta[1][0])
    print("2 -", pergunta[1][1])
    print("3 -", pergunta[1][2])

    resposta = 0
    while resposta < 1 or resposta > 3:
        resposta = int(input("Sua resposta: "))
        if resposta < 1 or resposta > 3:
            print("Digite uma opcao entre 1 e 3.")

    respondidas = respondidas + 1

    if resposta == pergunta[2]:
        print("Correto!")
        pontos = pontos + 1
    else:
        print("Resposta incorreta. A resposta certa era:", pergunta[1][pergunta[2] - 1])

print("\n" + "=" * 40)
print("             RESULTADO")
print("=" * 40)
print("Perguntas respondidas:", respondidas)
print("Pontuacao:", pontos, "de", len(perguntas))

if pontos == len(perguntas):
    print("Excelente! Voce acertou tudo.")
elif pontos >= 5:
    print("Muito bem! Voce conhece bastante.")
elif pontos >= 3:
    print("Bom comeco! Continue estudando.")
else:
    print("Vale revisar os conteudos e tentar novamente.")
