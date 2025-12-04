from database import criar_tabela
import crud

# -*- coding: utf-8 -*-

def menu():
    criar_tabela()

    while True:
        print("\n--- SISTEMA DE USUARIOS ---")
        print("1 - Cadastrar usuario")
        print("2 - Listar usuarios")
        print("3 - Editar usuario")
        print("4 - Excluir usuario")
        print("5 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Nome: ")
            email = input("Email: ")
            senha = input("Senha: ")
            crud.criar_usuario(nome, email, senha)
            print("Usuário cadastrado!")

        elif opcao == "2":
            usuarios = crud.listar_usuarios()
            print("\n--- Usuários cadastrados ---")
            for u in usuarios:
                print(f"ID: {u[0]} - Nome: {u[1]} - Email: {u[2]}")

        elif opcao == "3":
            id = int(input("ID do usuário: "))
            nome = input("Novo nome: ")
            email = input("Novo email: ")
            senha = input("Nova senha: ")
            crud.atualizar_usuario(id, nome, email, senha)
            print("Usuário atualizado!")

        elif opcao == "4":
            id = int(input("ID do usuário: "))
            crud.deletar_usuario(id)
            print("Usuário deletado!")

        elif opcao == "5":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")

menu()
