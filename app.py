import os

restaurantes = [{"nome":"Kaza", "categoria":"Japonês", "ativo":False},
                {"nome":"BocaSanta", "categoria":"Pizzaria", "ativo":True},
                {"nome":"Helena Burguer", "categoria":"Hamburgueria", "ativo":False}
]

def main():
    os.system("cls")
    nome_programa()
    listar_opcoes()
    escolher_opcao()

def nome_programa():    
    print ("Sabor Express\n")

def listar_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar status de restaurantes')
    print('4. Sair\n')

def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
     
        if opcao_escolhida == 1:
            cadastrar_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_status_restaurante()
        elif opcao_escolhida == 4:
            encerrar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()

def encerrar_app():
    exibir_subtitulo("Encerrando aplicativo")

def opcao_invalida():
    print("Opção inválida")
    voltar_menu()

def cadastrar_restaurante():
    exibir_subtitulo("Cadastro de novo restaurante")
    nome = input("Nome do restaurante: ")
    categoria = input(f"Categoria do restaurante {nome}: ")
    dados_restaurante = {"nome":nome,"categoria":categoria,"ativo":False}

    restaurantes.append(dados_restaurante)
    print(f"\nRestaurante {nome} cadastrado com sucesso!")
    voltar_menu()

def listar_restaurantes():
    exibir_subtitulo("Listando restaurantes")

    for r in restaurantes:
        nome_restaurante = r["nome"]
        categoria_restaurante = r["categoria"]
        if (r["ativo"]):
            ativo = "Ativado"
        else:
            ativo = "Desativado"
        print(f"- {nome_restaurante.ljust(20)} - {categoria_restaurante.ljust(20)} - {ativo}")
    voltar_menu()

def alternar_status_restaurante():
    exibir_subtitulo("Alternando estado do restaurante")
    nome = input("Digite do restaurante que deseja alternar o estado: ")
    restaurante_encontrado = False

    for r in restaurantes:
        if nome == r["nome"]:
            restaurante_encontrado = True
            r["ativo"] = not r["ativo"]
            if r["ativo"]:
                print(f"O restaurante {nome} foi ativado com sucesso!")
            else:
                print(f"O restaurante {nome} foi desativado com sucesso!")

    if not (restaurante_encontrado):
        print("Restaurante não encontrado")

    voltar_menu()

def voltar_menu():
    input("Aperte qualquer tecla para retornar ao menu\n")
    main()

def exibir_subtitulo(texto):
    os.system("cls")
    linha = "=" * len(texto)
    print(linha)
    print(texto)
    print(linha)
    print()


if __name__ == "__main__":
    main()


