from random import randint

def sorteia(lista):
    print("=-="*20)
    for cont in range(0,5):
        lista.append(randint(1,10))
    print(f"Sua lista: {lista}")
    print("=-="*20)




def somaPar(lista):
    soma = 0
    for item in lista:
        if item % 2 == 0:
            soma += item
    print(f"Somando os valores pares da {lista}: {soma}")


#Programa Principal
numeros=list()
sorteia(numeros)
somaPar(numeros)