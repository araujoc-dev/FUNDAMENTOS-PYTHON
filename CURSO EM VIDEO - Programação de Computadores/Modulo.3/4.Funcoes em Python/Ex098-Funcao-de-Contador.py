from time import sleep

def contador(i , f , p):
    if p < 0:
        p *=-1

    if p == 0:
        p=1

    print(f"Contando de {i} A {f} Pulando de {p}")

    if i < f:
        cont = i
        while cont <= f:
            print(f"{cont} ", end='', flush=True)
            sleep(0.2)
            cont+=p
        print("FIM!")
    else:
        cont = i
        while cont >= f:
            print(f"{cont} ", end='', flush=True)
            sleep(0.2)
            cont-=p
    print("FIM!")


# Programa principal
contador(1, 10 , 1)
contador(10, 0 , 2)
ini=int(input("Inicio: "))
fim=int(input("Fim: "))
pas=int(input("Passo: "))
contador(ini, fim , pas)