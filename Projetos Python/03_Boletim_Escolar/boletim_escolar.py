# PROJETO 3 — BOLETIM ESCOLAR
# Conteúdos: listas, dicionários, while, for, condições, médias e acumuladores.

alunos = []
opcao = 0

while opcao != 4:
    print("\n" + "=" * 35)
    print("          BOLETIM ESCOLAR")
    print("=" * 35)
    print("1 - Cadastrar aluno")
    print("2 - Listar boletins")
    print("3 - Consultar estatisticas")
    print("4 - Sair")

    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        nome = input("Nome do aluno: ").strip()
        nota1 = float(input("Primeira nota: "))
        nota2 = float(input("Segunda nota: "))
        nota3 = float(input("Terceira nota: "))

        media = (nota1 + nota2 + nota3) / 3

        if media >= 7:
            situacao = "Aprovado"
        elif media >= 5:
            situacao = "Recuperacao"
        else:
            situacao = "Reprovado"

        aluno = {
            "nome": nome,
            "notas": [nota1, nota2, nota3],
            "media": media,
            "situacao": situacao
        }
        alunos.append(aluno)
        print("Aluno cadastrado com sucesso!")

    elif opcao == 2:
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            print("\n--- BOLETINS ---")
            for aluno in alunos:
                print("Aluno:", aluno["nome"])
                print("Notas:", aluno["notas"])
                print("Media:", round(aluno["media"], 2))
                print("Situacao:", aluno["situacao"])
                print("-" * 25)

    elif opcao == 3:
        if len(alunos) == 0:
            print("Cadastre alunos para gerar estatisticas.")
        else:
            soma_medias = 0
            aprovados = 0
            recuperacao = 0
            reprovados = 0

            for aluno in alunos:
                soma_medias = soma_medias + aluno["media"]

                if aluno["situacao"] == "Aprovado":
                    aprovados = aprovados + 1
                elif aluno["situacao"] == "Recuperacao":
                    recuperacao = recuperacao + 1
                else:
                    reprovados = reprovados + 1

            media_geral = soma_medias / len(alunos)
            print("\n--- ESTATISTICAS DA TURMA ---")
            print("Total de alunos:", len(alunos))
            print("Media geral:", round(media_geral, 2))
            print("Aprovados:", aprovados)
            print("Em recuperacao:", recuperacao)
            print("Reprovados:", reprovados)

    elif opcao == 4:
        print("Encerrando boletim escolar.")

    else:
        print("Opcao invalida.")
