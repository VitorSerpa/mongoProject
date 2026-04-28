from db import collectionCompra, collectionProduto, collectionUsuario
from datetime import datetime

def count_documents():
    return collectionCompra.count_documents({})

def list_docs(col):
    for d in col.find():
        print(d.get("id"), d.get("nome"))

def create_compra():
    id = count_documents() + 1

    while True:
        idProduto = int(input("ID produto (-1 listar / -2 sair): "))
        if idProduto == -2:
            return
        if idProduto == -1:
            list_docs(collectionProduto)
            continue

        produto = collectionProduto.find_one({"id": idProduto})
        if produto:
            preco = produto["preco"]
            break
        print("Produto não encontrado")

    while True:
        idUsuario = int(input("ID usuário (-1 listar / -2 sair): "))
        if idUsuario == -2:
            return
        if idUsuario == -1:
            list_docs(collectionUsuario)
            continue

        usuario = collectionUsuario.find_one({"id": idUsuario})
        if usuario:
            break
        print("Usuário não encontrado")

    doc = {
        "id": id,
        "idProduto": idProduto,
        "idUsuario": idUsuario,
        "preco_compra": preco,
        "data": datetime.now()
    }

    result = collectionCompra.insert_one(doc)
    print("Compra inserida:", result.inserted_id)