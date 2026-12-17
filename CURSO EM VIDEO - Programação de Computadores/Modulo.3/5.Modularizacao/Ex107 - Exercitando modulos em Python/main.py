from Ex107 import moeda

valor=int(input('Digite um preço: R$ '))

print(f'Metade de R${valor} é R${moeda.metade(valor)}\nO dobro de R${valor} é R${moeda.dobro(valor)}\nAumentando 10%, temos R${moeda.aumentar(valor)}')