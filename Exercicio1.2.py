def menu():
    print("\n1 - Cadastrar Evento")
    print("2 - Comprar ingresso")
    print("3 - Verificar disponibilidade")
    print("4 - Repor ingressos")
    print("5 - Sair")
    return input("Escolha uma opção: ")


nome = None
horario = None
quantidade = 0

while True:
    opcao = menu()

    if opcao == "1":
        nome = input("Nome do Evento: ")
        horario = input("Horário: ")
        try:
            quantidade = int(input("Quantidade de ingressos: "))
            print(f"Evento '{nome}' às {horario} com {quantidade} ingressos cadastrados.")
        except ValueError:
            print("Quantidade inválida. Digite um número inteiro.")

    elif opcao == "2":
        if nome is None:
            print("Nenhum evento cadastrado.")
        else:
            try:
                quantidade_compra = int(input("Quantos ingressos deseja comprar? "))
                if quantidade_compra <= 0:
                    print("Quantidade inválida.")
                elif quantidade_compra > quantidade:
                    print("Ingressos insuficientes.")
                else:
                    quantidade -= qtd_compra
                    print(f"{qtd_compra} ingresso(s) comprado(s) para '{nome}'.")
            except ValueError:
                print("Digite um número válido.")

    elif opcao == "3":
        if nome is None:
            print("Nenhum evento cadastrado.")
        else:
            print(f"Evento '{nome}' às {horario} tem {quantidade} ingresso(s) disponível(is).")

    elif opcao == "4":
        if nome is None:
            print("Nenhum evento cadastrado.")
        else:
            try:
                reposicao = int(input("Quantos ingressos deseja adicionar? "))
                if reposicao > 0:
                    quantidade += reposicao
                    print(f"{reposicao} ingresso(s) adicionados. Agora há {quantidade} no total.")
                else:
                    print("Quantidade inválida.")
            except ValueError:
                print("Digite um número válido.")

    elif opcao == "5":
        print("Saindo do sistema. Até mais!")
        break

    else:
        print("Opção inválida. Tente novamente.")
