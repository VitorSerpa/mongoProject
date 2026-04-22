from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from datetime import datetime

uri = "mongodb+srv://fatec-teste:fatec-teste@cluster0.87uhvbe.mongodb.net/?appName=Cluster0"

client = MongoClient(uri, server_api=ServerApi('1'))
global db
db = client.MercadoLivre
collectionUsuario = db.Usuario
collectionProduto = db.Produto
collectionCompra = db.Compra

def delete_usuario(nome, email):
    #Delete
    myquery = {"nome": nome, "email":email}
    mydoc =  collectionUsuario.delete_one(myquery)
    print("Deletado o usuário ",mydoc)

def delete_produto(nome):
    #Delete
    myquery = {"nome": nome}
    mydoc = collectionProduto.delete_one(myquery)
    print("Deletado o usuário ",mydoc)

def create_usuario():
    #Insert
    id = countDocuments(collectionUsuario) + 1
    print("\nInserindo um novo usuário")
    nome = input("Nome: ")
    email = input("Email: ")
    cpf = input("CPF: ")
    vendedorInput = input("É vendedor? 1 : Sim / 2 : Nao")
    vendedor = True
    if vendedorInput == "2":
        vendedor = False
    mydoc = { 
                "id" : id,
                "nome": nome, 
                "email": email, 
                "vendedor": vendedor, 
                "cpf": cpf
            }
    x = collectionUsuario.insert_one(mydoc)
    print("Documento inserido com ID ",x.inserted_id)

def create_compra():
    id = countDocuments(collectionCompra) + 1
    print("Realizando uma nova compra")
    while(True):
        idProduto = int(input("Digite o ID do produto: -1 Para Listar os produtos disponiveis, -2 Para Cancelar" ))
        if idProduto == -2:
            break
        if idProduto == -1:
            listDocuments(collectionProduto, {})
            continue
        produto = collectionProduto.find_one({"id": idProduto})
        if produto:
            preco_compra = produto.get("preco")
            break
        print("Produto nao encontrado")

    while True:
        idUsuario = int(input("Digite o ID do usuário: -1 para listar, -2 para cancelar: "))
        if idUsuario == -2:
            break
        if idUsuario == -1:
            listDocuments(collectionUsuario, {})
            continue
        usuario = collectionUsuario.find_one({"id": idUsuario})
        if usuario:
            idUsuario = usuario.get("id")
            break
        print("Usuário não encontrado")

    mydoc = { 
                "id" : id,
                "idProduto": idProduto, 
                "idUsuario": idUsuario, 
                "preco_compra" : preco_compra,
                "data": datetime.now()
            }
    x = collectionCompra.insert_one(mydoc)
    print("Documento compra inserido com ID ", x.inserted_id)

def countDocuments(mycol):
    return mycol.count_documents({})

def listDocuments(mycol, parameters):
    for document in mycol.find(parameters):
        print(document.get("id"), document.get("nome"))

def create_produto():
    mycol = db.Produto
    id = countDocuments(mycol) + 1
    nomeProduto = input("Digite nome do produto: ")
    nomeDescricao = input("Digite nome do descricao: ")
    preco = int(input("Digite preço do produto: "))
    idVendedor = int(input("Digite o ID do vendedor: -1 Para Listar os vendedores disponiveis"))
    if idVendedor == -1:
        listDocuments(collectionUsuario, {"vendedor" : True})
        idVendedor = int(input("Digite o ID do vendedor:"))
    
    mydoc = {
                "id" : id,
                "nome" : nomeProduto, 
                "descricao" : nomeDescricao, 
                "preco" : preco, 
                "idVendedor" : idVendedor
            }
    x = mycol.insert_one(mydoc)
    print("Documento inserido com ID: ", x.inserted_id)

def read_produto(produto):
    #Read
    print("Produto existentes: ")
    if not produto:
        mydoc = collectionProduto.find().sort("nome")
        for x in mydoc:
            print(x["nome"],x["descricao"])
        return
    
    myquery = {"nome": nome}
    mydoc = collectionProduto.find(myquery)
    for x in mydoc:
        print(x)
       

def read_usuario(nome):
    #Read
    mycol = db.Usuario
    print("Usuários existentes: ")
    if not nome:
        mydoc = mycol.find().sort("nome")
        for x in mydoc:
            print(x["nome"],x["cpf"])
    else:
        myquery = {"nome": nome}
        mydoc = mycol.find(myquery)
        for x in mydoc:
            print(x)

def update_usuario(nome):
    #Read
    mycol = db.Usuario
    myquery = {"nome": nome}
    mydoc = mycol.find_one(myquery)
    print("Dados do usuário: ",mydoc)
    nome = input("Mudar Nome:")
    if len(nome):
        mydoc["nome"] = nome

    email = input("Mudar Email:")
    if len(sobrenome):
        mydoc["sobrenome"] = sobrenome

    cpf = input("Mudar CPF:")
    if len(cpf):
        mydoc["cpf"] = cpf

    newvalues = { "$set": mydoc }
    mycol.update_one(myquery, newvalues)

key = 0
sub = 0
while (key != 'S'):
    print("1-CRUD Usuário")
    print("2-CRUD Produto")
    print("3-CRUD Compras")
    key = input("Digite a opção desejada? (S para sair) ")

    if (key == '1'):
        print("Menu do Usuário")
        print("1-Create Usuário")
        print("2-Read Usuário")
        print("3-Update Usuário")
        print("4-Delete Usuário")
        sub = input("Digite a opção desejada? (V para voltar) ")
        if (sub == '1'):
            print("Create usuario")
            create_usuario()
            
        elif (sub == '2'):
            nome = input("Read usuário, deseja algum nome especifico? ")
            read_usuario(nome)
        
        elif (sub == '3'):
            nome = input("Update usuário, deseja algum nome especifico? ")
            update_usuario(nome)

        elif (sub == '4'):
            print("delete usuario")
            nome = input("Nome a ser deletado: ")
            sobrenome = input("Sobrenome a ser deletado: ")
            delete_usuario(nome, sobrenome)
            
    elif (key == '2'):
        print("Menu do Usuário")
        print("1-Create Produto")
        print("2-Read Produto")
        print("3-Update Produto")
        print("4-Delete Produto")
        sub = input("Digite a opção desejada? (V para voltar) ")
        if (sub == '1'):
            print("Create uma compra")
            create_produto()
            
        elif (sub == '2'):
            nome = input("Read produto, deseja algum nome especifico? ")
            read_produto(nome)
        
        elif (sub == '3'):
            nome = input("Update usuário, deseja algum nome especifico? ")
            update_usuario(nome)

        elif (sub == '4'):
            print("delete usuario")
            nome = input("Nome a ser deletado: ")
            sobrenome = input("Sobrenome a ser deletado: ")
            delete_usuario(nome, sobrenome)
    elif (key == '3'):
        print("Menu do Usuário")
        print("1-Create Compra")
        print("2-Read Compra")
        print("3-Update Compra")
        print("4-Delete Compra")
        sub = input("Digite a opção desejada? (V para voltar) ")
        if (sub == '1'):
            print("Create Compra")
            create_compra()
            
        elif (sub == '2'):
            nome = input("Read produto, deseja algum nome especifico? ")
            read_produto(nome)
        
        elif (sub == '3'):
            nome = input("Update usuário, deseja algum nome especifico? ")
            update_usuario(nome)

        elif (sub == '4'):
            print("delete usuario")
            nome = input("Nome a ser deletado: ")
            sobrenome = input("Sobrenome a ser deletado: ")
            delete_usuario(nome, sobrenome)  

print("Tchau Prof...")
