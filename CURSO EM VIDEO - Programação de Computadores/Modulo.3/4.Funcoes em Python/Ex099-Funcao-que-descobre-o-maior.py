from time import sleep
def maior(*num):
    cont = maior = 0
    print('=-='*25)
    print("Analisando os valores passados... ")
    for valor in num:
        print(f"{valor} ", end='', flush=True)
        sleep(0.3)
        if cont == 0:
            maior=valor
        else:
            if valor>maior:
                maior=valor
        cont += 1
    print(f"Foram informados {cont} valores ao todo.")
    print(f"O maior valor informardo foi {maior}")
#Programa Principal
maior(2,9,4,5,7,1)
maior(2,7,3,6,2,6,3)
maior(9,4,5,3,7)