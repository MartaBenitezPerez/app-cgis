from bson.objectid import ObjectId
from esquemas.pacientes_esquema import PacienteBajaEsquema
from esquemas.tensiones_esquema import TensionBajaEsquema

class GestorBajas:
    def __init__(self, modelo):
        self.modelo = modelo

    def eliminar_paciente_completo(self, datos: PacienteBajaEsquema):
        self.modelo.pacientes.delete_one({"_id": ObjectId(datos.id_mongo)})
        self.modelo.tensiones.delete_many({"idPaciente": datos.id_custom})
        return True

    def eliminar_medicion_tension(self, datos: TensionBajaEsquema):
        self.modelo.tensiones.delete_one({"_id": ObjectId(datos.id_tension_mongo)})
        return True