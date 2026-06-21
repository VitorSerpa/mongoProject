import usuarios
import produtos
import compras

while True:
    print("\n1-Usuário\n2-Produto\n3-Compra\nS-Sair")
    op = input("Opção: ")

    if op == "1":
        print("1-Create\n2-Read\n3-Update\n4-Delete")
        sub = input("Opção: ")

        if sub == "1":
            usuarios.create_usuario()
        elif sub == "2":
            nome = input("Deseja procurar um nome especifico? Digite Enter para pular: ")
            usuarios.read_usuario(nome)
        elif sub == "3":
            while True:
                entrada = input("Digite o ID do Produto (-1 para listar, 0 para sair): ")
                id = int(entrada)
                if id == -1:
                    usuarios.list_usuarios()
                    continue
                if id == 0:
                    break 
                
                usuarios.update_usuario(id)
                break
            
        elif sub == "4":
            nome = input("Nome: ")
            email = input("Email: ")
            usuarios.delete_usuario(nome, email)

    elif op == "2":
        print("1-Create\n2-Read\n3-Update\n4-Delete")
        sub = input("Opção: ")

        if sub == "1":
            produtos.create_produto()
        elif sub == "2":
            nome = input("Nome para buscar: (Digite Enter para pular) ")
            produtos.read_produto(nome)
        elif sub == "3":
            while True:
                entrada = input("Digite o ID do Produto (-1 para listar, 0 para sair): ")
                id = int(entrada)
                if id == -1:
                    produtos.list_produtos()
                    continue
                if id == 0:
                    break 
                
                produtos.update_produto(id)
                break
        elif sub == "4":
            nome = input("Nome: ")
            produtos.delete_produto(nome)

    elif op == "3":
        print("1-Create\n2-Read\n3-Update\n4-Delete")
        sub = input("Opção: ")

        if sub == "1":
            compras.create_compra()
        elif sub == "2":
            compras.read_compras()
        elif sub == "3":
            while True:
                entrada = input("Digite o ID da Compra (-1 para listar, 0 para sair): ")
                id = int(entrada)
                if id == -1:
                    compras.read_compras()
                    continue
                if id == 0:
                    break

                compras.update_compra(id)
                break
        elif sub == "4":
            while True:
                entrada = input("Digite o ID da Compra (-1 para listar, 0 para sair): ")
                id = int(entrada)
                if id == -1:
                    compras.read_compras()
                    continue
                if id == 0:
                    break

                compras.delete_compra(id)
                break

    elif op.upper() == "S":
        break

print("Tchau!")