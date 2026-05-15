from esquemas.pacientes_esquema import PacienteBajaEsquema
from esquemas.tensiones_esquema import TensionBajaEsquema
from bson.objectid import ObjectId

class GestorBajas:
    def __init__(self, modelo):
        self.modelo = modelo

    def eliminar_paciente(self, datos: PacienteBajaEsquema):
        # Borra paciente por su ID de MongoDB y sus tensiones por su ID custom
        self.modelo.pacientes.delete_one({"_id": ObjectId(datos.id_mongo)})
        self.modelo.tensiones.delete_many({"idPaciente": datos.id_custom})
        return True

    def eliminar_tension(self, datos: TensionBajaEsquema):
        # Borra una única medición por su ID de MongoDB
        return self.modelo.tensiones.delete_one({"_id": ObjectId(datos.id_tension_mongo)})