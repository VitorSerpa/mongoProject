from db import collectionCompra, collectionProduto, collectionUsuario
from datetime import datetime
from produtos import read_produto

def count_documents():
    return collectionCompra.count_documents({})

def list_docs(col):
    for d in col.find():
        print(d.get("id"), d.get("nome"))

def read_compras(idUsuario=None, idProduto=None):
    filtro = {}

    if idUsuario:
        filtro["idUsuario"] = idUsuario
    if idProduto:
        filtro["idProduto"] = idProduto

    docs = collectionCompra.find(filtro).sort("data", -1)

    for d in docs:
        produto = collectionProduto.find_one({"id": d["idProduto"]})
        usuario = collectionUsuario.find_one({"id": d["idUsuario"]})

        nome_produto = produto["nome"] if produto else "Produto removido"
        nome_usuario = usuario["nome"] if usuario else "Usuário removido"

        print(f"[{d['id']}] {nome_produto} — {nome_usuario} — R${d['preco_compra']:.2f} — {d['data'].strftime('%d/%m/%Y %H:%M')}")
    
def update_compra(id):
    compra = collectionCompra.find_one({"id": id})
    if not compra:
        print("Compra não encontrada")
        return

    print(f"Compra atual — Produto: {compra['idProduto']} | Usuário: {compra['idUsuario']} | Preço: {compra['preco_compra']}")

    update = {}

    novo_idProduto = input("Novo ID produto (Enter para manter): ")
    if novo_idProduto:
        produto = collectionProduto.find_one({"id": int(novo_idProduto)})
        if not produto:
            print("Produto não encontrado, campo ignorado")
        else:
            update["idProduto"] = int(novo_idProduto)
            update["preco_compra"] = produto["preco"]
            

    novo_idUsuario = input("Novo ID usuário (Enter para manter): ")
    if novo_idUsuario:
        usuario = collectionUsuario.find_one({"id": int(novo_idUsuario)})
        if not usuario:
            print("Usuário não encontrado, campo ignorado")
        else:
            update["idUsuario"] = int(novo_idUsuario)

    if update:
        collectionCompra.update_one({"id": id}, {"$set": update})
        print("Compra atualizada com sucesso")
    else:
        print("Nenhuma alteração realizada")



def delete_compra(id):
    compra = collectionCompra.find_one({"id": id})
    if not compra:
        print("Compra não encontrada")
        return

    confirmacao = input(f"Confirmar exclusão da compra {id}? (s/n): ")
    if confirmacao.lower() != "s":
        print("Operação cancelada")
        return

    result = collectionCompra.delete_one({"id": id})
    print("Deletado:", result.deleted_count)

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

    collectionProduto.update_one({"id": idProduto}, {"$inc": {"quantidadeVendas": 1}})

    print("Compra inserida:", result.inserted_id)