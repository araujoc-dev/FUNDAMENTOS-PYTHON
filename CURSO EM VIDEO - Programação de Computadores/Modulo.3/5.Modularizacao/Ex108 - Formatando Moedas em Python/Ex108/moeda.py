def dobro(valor=0):
    return valor * 2

def metade(valor=0):
    return valor / 2

def aumentar(valor=0):
    valor += valor * 0.10
    return valor

def moeda(preco=0,moeda='R$'):
    return f'{moeda}{preco:.2f}'.replace('.',',')