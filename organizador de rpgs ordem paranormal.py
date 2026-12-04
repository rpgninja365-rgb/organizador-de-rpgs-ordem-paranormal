
import os
print("Rpg - Fichário do Ordem Paranormal")

personagem = []
sessoes = []

def salvar_arquivo():
    with open("agentes_ordem.txt", "w", encoding="utf-8") as arquivo:
        for agente in personagem:
            arquivo.write(f"Nome: {agente['nome']}\n")
            arquivo.write(f"Origem: {agente['origem']}\n")
            arquivo.write(f"Classe: {agente['classe']}\n")
            arquivo.write(f"Patente: {agente['patente']}\n")
            arquivo.write(f"NEX: {agente['nex']}%\n")
            arquivo.write(f"Força: {agente['forca']}\n")
            arquivo.write(f"Agilidade: {agente['agilidade']}\n")
            arquivo.write(f"Vigor: {agente['vigor']}\n")
            arquivo.write(f"Intelecto: {agente['intelecto']}\n")
            arquivo.write(f"Presença: {agente['presenca']}\n")
            arquivo.write(f"Pontos de Vida: {agente['pontos_de_vida']}\n")
            arquivo.write(f"Pontos de Esforço: {agente['pontos_de_esforco']}\n")
            arquivo.write(f"Sanidade: {agente['sanidade']}\n")
            arquivo.write(f"História: {agente['historia']}\n\n")

def salvar_sessoes():
    with open("historico_sessoes.txt", "w", encoding="utf-8") as arquivo:
        for sessao in sessoes:
            arquivo.write(f"Data: {sessao['data']}\n")
            arquivo.write(f"Resumo: {sessao['resumo']}\n\n")

def criar_sessao():
    sessao = {}

    sessao["data"] = input("Digite a data da sessão: ")
    sessao["resumo"] = input("Digite o resumo da sessão: ")

    sessoes.append(sessao)

    print("Sessão registrada com sucesso!")

def ler_numero(mensagem, limite=2):
    while True:
        numero = input(mensagem)

        if numero.isdigit() and len(numero) <= limite:
            return numero

        print("Digite um número válido.")


while True:
    print("\nMenu Principal")
    print("1 - Criar Um Agente(Personagem)")
    print("2 - Listar Agentes Cadastrados")
    print("3 - Editar Um Agente")
    print("4 - Excluir Um Agente")
    print("5 - Salvar Agentes Cadastrados")
    print("6 - criar sessão")
    print("7 - salvar sessão")
    print("8 - ler sessaoes")
    print("9 - Sair do Programa")


    selecao = input("Escolha uma opção: ")

    if selecao == "1":
        agente = {}

        print("\ncriando um novo agente...")

        agente["nome"] = input("Digite o nome do agente: ")
        agente["origem"] = input("Digite a origem do agente: ")
        agente["classe"] = input("Digite a classe do agente: ")
        agente["patente"] = input("Digite a patente do agente: ")
        agente["nex"] = ler_numero("Digite a (%) NEX do agente: ", 3)

        print("\nAtributos do agente:")

        agente["forca"] = int(ler_numero("Digite a força do agente: ", 1))
        agente["agilidade"] = int(ler_numero("Digite a agilidade do agente: ", 1))
        agente["vigor"] = int(ler_numero("Digite o vigor do agente: ", 1))
        agente["intelecto"] = int(ler_numero("Digite o intelecto do agente: ", 1))
        agente["presenca"] = int(ler_numero("Digite a presença do agente: ", 1))

        print("\nRecursos do agente:")

        agente["pontos_de_vida"] = int(ler_numero("Digite os pontos de vida do agente: ", 3))
        agente["pontos_de_esforco"] = int(ler_numero("Digite os pontos de esforço do agente: ", 3))
        agente["sanidade"] = int(ler_numero("Digite a sanidade do agente: ", 3))
        agente["historia"] = input("Digite a história do agente: ")

        personagem.append(agente)
        print("Agente criado com sucesso!")

    elif selecao == "2":
        if len(personagem) == 0:
            print("Nenhum agente cadastrado.")
        else:
            print("\nAgentes cadastrados:")
            for i, agente in enumerate(personagem):
                print(f"\nAgente {i + 1}:")
                print(f"Nome: {agente['nome']}")
                print(f"Classe: {agente['classe']}")
                print(f"NEX: {agente['nex']}%")
                print(f"Patente: {agente['patente']}")

    elif selecao == "3":
        if len(personagem) == 0:
            print("Nenhum agente cadastrado para editar.")
        else:
            print("\nAgentes cadastrados:")
            for i, agente in enumerate(personagem):
                print(f"{i + 1} - {agente['nome']}")

            indice = int(ler_numero("Digite o número do agente que deseja editar: ", 3)) - 1

            if 0 <= indice < len(personagem):
                agente = personagem[indice]
                print("Pressione Enter para manter o valor atual.")

                campos = [
                    "nome", "origem", "classe", "patente", "nex",
                    "agilidade", "forca", "intelecto",
                    "presenca", "vigor", "pontos_de_vida",
                    "pontos_de_esforco", "sanidade", "historia"
                ]

                for campo in campos:
                    novo = input(f"{campo} [{agente[campo]}]: ")

                    if novo != "":
                        if campo in [
                            "agilidade", "forca", "intelecto",
                            "presenca", "vigor", "pontos_de_vida",
                            "pontos_de_esforco", "sanidade"
                        ]:
                            if novo.isdigit():
                                agente[campo] = int(novo)
                            else:
                                print("Digite um número válido.")
                        elif campo == "nex":
                            if novo.isdigit():
                                agente[campo] = novo
                            else:
                                print("Digite um número válido.")
                        else:
                            agente[campo] = novo

                print("Agente atualizado!")

            else:
                print("Agente não encontrado.")

    elif selecao == "4":
        if len(personagem) == 0:
            print("Nenhum agente cadastrado para excluir.")

        else:
            for i, agente in enumerate(personagem):
                print(f"{i + 1} - {agente['nome']}")

            numero = int(ler_numero("Digite o número do agente que deseja excluir: ", 3)) - 1

            if 0 <= numero < len(personagem):
                removido = personagem.pop(numero)
                print(f"Agente {removido['nome']} excluído com sucesso!")
            else:
                print("Número inválido / Agente não encontrado.")

    elif selecao == "5":
        salvar_arquivo()
        print("Arquivo salvo em:", os.path.abspath("agentes_ordem.txt"))
        print("Agentes salvos com sucesso!")

    elif selecao == "6":
        sessao = {}

        sessao["data"] = input("Digite a data da sessão: ")
        sessao["resumo"] = input("Digite o resumo da sessão: ")

        sessoes.append(sessao)

        print("Sessão registrada com sucesso!")

    elif selecao == "7":
        with open("historico_sessoes.txt", "w", encoding="utf-8") as arquivo:
            for sessao in sessoes:
                arquivo.write(f"Data: {sessao['data']}\n")
                arquivo.write(f"Resumo: {sessao['resumo']}\n\n")

        print("Sessões salvas com sucesso!")
        print("Arquivo salvo em:", os.path.abspath("historico_sessoes.txt"))

    elif selecao == "8":
        if len(sessoes) == 0:
            print("Nenhuma sessão registrada.")
        else:
            for i, sessao in enumerate(sessoes):
                print(f"\n--- Sessão {i + 1} ---")
                print(f"Data: {sessao['data']}")
                print(f"Resumo: {sessao['resumo']}")

    elif selecao == "9":
        print("Saindo do programa...")
        break

    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")
