def dobro(valor=0,formato=False):
    res = valor * 2
    return res if not formato else moeda(res)

def metade(valor=0,formato=False):
    res = valor / 2
    return res if not formato else moeda(res)

def aumentar(valor=0, taxa=0, formato=False):
    res = valor + (valor*taxa/100)
    return res if not formato else moeda(res)

def diminuir (valor=0, taxa=0, formato=False):
    res = valor - (valor*taxa/100)
    return res if not formato else moeda(res)

def moeda(valor=0,moeda='R$: '):
    return f'{moeda}{valor:.2f}'.replace('.',',')

def resumo(valor=0, taxaa=10, taxar=5):
    print('-' * 30)
    print('RESUMO DO VALOR'.center(30))
    print('-'*30)
    print(f'Preço analisado: \t{moeda(valor)}')
    print(f'Metade do valor \t{metade(valor,True)}')
    print(f'Dobro do preço: \t{dobro(valor,True)}')
    print(f'{taxaa}% de aumento: \t{aumentar(valor,taxaa,True)}')
    print(f'{taxar}% de redução: \t{diminuir(valor ,taxar,True)}')
    print('-'*30)