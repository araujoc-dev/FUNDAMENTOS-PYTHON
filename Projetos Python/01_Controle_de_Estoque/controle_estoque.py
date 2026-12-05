# PROJETO 1 — CONTROLE DE ESTOQUE


produtos = []

opcao = 0

while opcao != 5:
    print("\n" + "=" * 35)
    print("       CONTROLE DE ESTOQUE")
    print("=" * 35)
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Registrar entrada")
    print("4 - Registrar venda/saida")
    print("5 - Encerrar")

    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        nome = input("Nome do produto: ").strip()
        preco = float(input("Preco unitario: R$ "))
        quantidade = int(input("Quantidade inicial: "))

        produto = {
            "nome": nome,
            "preco": preco,
            "quantidade": quantidade
        }
        produtos.append(produto)
        print("Produto cadastrado!")

    elif opcao == 2:
        if len(produtos) == 0:
            print("Nenhum produto cadastrado.")
        else:
            print("\n--- PRODUTOS CADASTRADOS ---")
            total_estoque = 0
            for produto in produtos:
                valor = produto["preco"] * produto["quantidade"]
                total_estoque = total_estoque + valor
                print("Produto:", produto["nome"])
                print("Preco: R$", produto["preco"])
                print("Quantidade:", produto["quantidade"])
                print("Valor em estoque: R$", round(valor, 2))
                print("-" * 25)
            print("Valor total armazenado: R$", round(total_estoque, 2))

    elif opcao == 3:
        if len(produtos) == 0:
            print("Cadastre um produto primeiro.")
        else:
            for indice in range(len(produtos)):
                print(indice, "-", produtos[indice]["nome"])
            escolha = int(input("Numero do produto: "))
            if escolha >= 0 and escolha < len(produtos):
                entrada = int(input("Quantidade que entrou: "))
                if entrada > 0:
                    produtos[escolha]["quantidade"] = produtos[escolha]["quantidade"] + entrada
                    print("Estoque atualizado!")
                else:
                    print("A quantidade deve ser maior que zero.")
            else:
                print("Produto inexistente.")

    elif opcao == 4:
        if len(produtos) == 0:
            print("Cadastre um produto primeiro.")
        else:
            for indice in range(len(produtos)):
                print(indice, "-", produtos[indice]["nome"],
                      "| Disponivel:", produtos[indice]["quantidade"])
            escolha = int(input("Numero do produto: "))
            if escolha >= 0 and escolha < len(produtos):
                saida = int(input("Quantidade vendida: "))
                if saida > 0 and saida <= produtos[escolha]["quantidade"]:
                    produtos[escolha]["quantidade"] = produtos[escolha]["quantidade"] - saida
                    print("Venda registrada!")
                elif saida <= 0:
                    print("A quantidade deve ser maior que zero.")
                else:
                    print("Estoque insuficiente.")
            else:
                print("Produto inexistente.")

    elif opcao == 5:
        print("Sistema encerrado. Ate mais!")

    else:
        print("Opcao invalida.")
