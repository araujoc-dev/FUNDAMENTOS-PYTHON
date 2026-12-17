from Ex108 import moeda

valor=int(input('Digite um preço: R$ '))

print(f'Metade de R${moeda.moeda(valor)} é R${moeda.moeda(moeda.metade(valor))}\nO dobro de R${moeda.moeda(valor)} é R${moeda.moeda(moeda.dobro(valor))}\nAumentando 10%, temos R${moeda.moeda(moeda.aumentar(valor))}')