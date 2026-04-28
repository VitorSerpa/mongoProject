from db import collectionUsuario

def count_documents():
    return collectionUsuario.count_documents({})

def list_docs(col):
    for d in col.find():
        print(d.get("id"), d.get("nome"))

def list_usuarios():
    for d in collectionUsuario.find():
        print(d.get("id"), d.get("nome"))

def create_usuario():
    id = count_documents() + 1
    nome = input("Nome: ")
    email = input("Email: ")
    cpf = input("CPF: ")
    vendedor = input("É vendedor? 1:Sim / 2:Nao ") == "1"

    doc = {
        "id": id,
        "nome": nome,
        "email": email,
        "cpf": cpf,
        "vendedor": vendedor
    }

    result = collectionUsuario.insert_one(doc)
    print("Inserido:", result.inserted_id)


def read_usuario(id=None):
    if id:
        docs = collectionUsuario.find({"id": id})
    else:
        docs = collectionUsuario.find().sort("nome")

    for d in docs:
        print(d)

def delete_usuario(nome, email):
    result = collectionUsuario.delete_one({"nome": nome, "email": email})
    print("Deletado:", result.deleted_count)

def update_usuario(id):
    user = collectionUsuario.find_one({"id": id})
    if not user:
        print("Usuário não encontrado")
        return

    novo_nome = input("Novo nome: ")
    novo_email = input("Novo email: ")
    novo_cpf = input("Novo CPF: ")

    update = {}

    if novo_nome:
        update["nome"] = novo_nome
    if novo_email:
        update["email"] = novo_email
    if novo_cpf:
        update["cpf"] = novo_cpf

    if update:
        collectionUsuario.update_one({"id": id}, {"$set": update})
        print("Atualizado com sucesso")