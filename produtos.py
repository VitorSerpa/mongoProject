from db import collectionProduto, collectionUsuario

def count_documents():
    return collectionProduto.count_documents({})

def list_vendedores():
    for u in collectionUsuario.find({"vendedor": True}):
        print(u["id"], u["nome"])

def list_produtos():
    for u in collectionProduto.find({}):
        print(u["id"], u["nome"])

def create_produto():
    id = count_documents() + 1
    nome = input("Nome do produto: ")
    descricao = input("Descrição: ")
    preco = float(input("Preço: "))

    idVendedor = int(input("ID vendedor (-1 listar): "))
    if idVendedor == -1:
        list_vendedores()
        idVendedor = int(input("ID vendedor: "))

    doc = {
        "id": id,
        "nome": nome,
        "descricao": descricao,
        "preco": preco,
        "idVendedor": idVendedor
    }

    result = collectionProduto.insert_one(doc)
    print("Inserido:", result.inserted_id)

def update_produto():
    return


def read_produto(nome=None):
    if nome:
        docs = collectionProduto.find({"nome": nome})
    else:
        docs = collectionProduto.find()

    for d in docs:
        print(d)

def delete_produto(nome):
    result = collectionProduto.delete_one({"nome": nome})
    print("Deletado:", result.deleted_count)