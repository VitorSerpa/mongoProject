from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

uri = "mongodb+srv://fatec-teste:fatec-teste@cluster0.87uhvbe.mongodb.net/?appName=Cluster0"

client = MongoClient(uri, server_api=ServerApi('1'))
db = client.MercadoLivre

collectionUsuario = db.Usuario
collectionProduto = db.Produto
collectionCompra = db.Compra