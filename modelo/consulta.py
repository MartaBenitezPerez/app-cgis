from dependencias.database import Database

class Consulta:
    def __init__(self):
        db = Database()
        self.pacientes = db.pacientes()
        self.tensiones = db.tensiones()

    def obtener_pacientes(self): return list(self.pacientes.find())
    def obtener_tensiones(self, id_c): return list(self.tensiones.find({"idPaciente": id_c}))
    def agregar_paciente_doc(self, doc): return self.pacientes.insert_one(doc)
    def agregar_tension_doc(self, doc): return self.tensiones.insert_one(doc)