def ficha(jog='--Desconhecido--',gol=0):
    print(f"O Jogador {jog} fez {gol} Gol(s) no campeonato.")


#Principal
nome = str(input("Nome do Jogador: "))
gols = str(input("Numero de Gols: "))
if gols.isnumeric():
    gols = int(gols)
else:
    gols = 0
if nome.strip() == '':
    ficha(gol=gols)
else:
    ficha(nome,gols)