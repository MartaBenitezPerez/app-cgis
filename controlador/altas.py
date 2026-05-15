from esquemas.pacientes_esquema import PacienteAltaEsquema
from esquemas.tensiones_esquema import TensionAltaEsquema

class GestorAltas:
    def __init__(self, modelo):
        self.modelo = modelo

    def guardar_paciente(self, datos: PacienteAltaEsquema):
        return self.modelo.agregar_paciente_doc(datos.model_dump())

    def guardar_tension(self, datos: TensionAltaEsquema):
        return self.modelo.agregar_tension_doc(datos.model_dump())