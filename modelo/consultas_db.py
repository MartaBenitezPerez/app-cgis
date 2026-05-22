from bson import ObjectId

class ConsultasDB:
    def __init__(self, db_client):
        self.db = db_client

    def buscar_todos(self, col): return list(self.db.obtener_coleccion(col).find())
    def buscar_por_filtro(self, col, f): return list(self.db.obtener_coleccion(col).find(f))
    def insertar(self, col, doc): return self.db.obtener_coleccion(col).insert_one(doc)
    def actualizar(self, col, id_s, val): return self.db.obtener_coleccion(col).update_one({"_id": ObjectId(id_s)}, {"$set": val})
    def borrar(self, col, id_s): return self.db.obtener_coleccion(col).delete_one({"_id": ObjectId(id_s)})
    def borrar_muchos(self, col, f): return self.db.obtener_coleccion(col).delete_many(f)