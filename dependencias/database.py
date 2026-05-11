from pymongo import MongoClient

class Database:
    def __init__(self):
        self.client = MongoClient("mongodb://localhost:27017/")
        self.db = self.client["my_app"]

    def pacientes(self):
        return self.db["pacientes"]

    def tensiones(self):
        return self.db["tensiones"]