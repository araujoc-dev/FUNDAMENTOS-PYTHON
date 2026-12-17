from Ex109 import moeda

valor=int(input('Digite um preço: R$ '))

print(f'Metade de {moeda.moeda(valor)} é {moeda.metade(valor,True)}\nO dobro de {moeda.moeda(valor)} é {moeda.dobro(valor,True)}\nAumentando 10%, temos {moeda.aumentar(valor, 10, True)}')