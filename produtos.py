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

def update_produto(id):
    produto = collectionProduto.find_one({"id": id})
    if not produto:
        print("Produto não encontrado")
        return

    novo_nome = input("Novo nome: ")
    nova_descricao = input("Nova descrição: ")
    novo_preco = input("Novo preço: ")
    novo_idVendedor = input("Novo ID vendedor (-1 para listar): ")

    if novo_idVendedor == "-1":
        list_vendedores()
        novo_idVendedor = input("Novo ID vendedor: ")

    update = {}

    if novo_nome:
        update["nome"] = novo_nome
    if nova_descricao:
        update["descricao"] = nova_descricao
    if novo_preco:
        update["preco"] = float(novo_preco)
    if novo_idVendedor:
        update["idVendedor"] = int(novo_idVendedor)

    if update:
        collectionProduto.update_one({"id": id}, {"$set": update})
        print("Atualizado com sucesso")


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