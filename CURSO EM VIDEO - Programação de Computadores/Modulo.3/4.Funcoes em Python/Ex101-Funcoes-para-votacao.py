def voto():
    from datetime import datetime
    idade = datetime.now().year - ano
    if idade < 16:
        return f"Com {idade} anos: Não Vota!"
    elif 16 >= idade < 18 or idade > 65:
        return f"Com {idade} anos: Voto Opcional!"
    else:
        return f"Com {idade} anos: Voto Obrigatório!"



#Principal
ano = int(input("Digite seu ano de nascimento: "))
voto()
print(voto())