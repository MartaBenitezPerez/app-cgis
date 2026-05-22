from pymongo import MongoClient

class ClientDatabase:
    def __init__(self, uri="mongodb://localhost:27017/", db_name="my_app"):
        self.client = MongoClient(uri)
        self.db = self.client[db_name]

    def obtener_coleccion(self, nombre_coleccion):
        return self.db[nombre_coleccion]