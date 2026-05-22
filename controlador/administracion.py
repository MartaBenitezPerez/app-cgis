from datetime import datetime
from esquemas.pacientes import PacienteEsquema
from esquemas.tensiones import TensionEsquema
from esquemas.listas import ListaEsquema

class ControladorAdministracion:
    def __init__(self, modelo):
        self.modelo = modelo

    def obtener_mapa_pacientes(self):
        return {p.get("id"): p.get("nombre") for p in self.modelo.buscar_todos("pacientes")}

    def obtener_id_por_nombre(self, n):
        for p in self.modelo.buscar_todos("pacientes"):
            if p.get("nombre") == n: return p.get("id")
        return None

    def listar_pacientes(self): return self.modelo.buscar_todos("pacientes")
    
    def dar_alta_paciente(self, d: PacienteEsquema):
        pay = d.model_dump(); pay["género"] = pay.pop("genero")
        return self.modelo.insertar("pacientes", pay)

    def modificar_paciente(self, id_m: str, d: PacienteEsquema):
        pay = d.model_dump(); pay["género"] = pay.pop("genero")
        return self.modelo.actualizar("pacientes", id_m, pay)

    def dar_baja_paciente(self, id_m: str, id_c: str):
        self.modelo.borrar("pacientes", id_m)
        self.modelo.borrar_muchos("tensiones", {"idPaciente": id_c})
        self.modelo.borrar_muchos("listas", {"idPaciente": id_c})
        return True

    def registrar_en_lista(self, id_c: str, serv: str):
        return self.modelo.insertar("listas", ListaEsquema(idPaciente=id_c, fecha_prevista=datetime.now(), servicio=serv, estado="pendiente").model_dump())

    def obtener_consultas_pendientes(self): return self.modelo.buscar_por_filtro("listas", {"servicio": "consulta", "estado": "pendiente"})
    def obtener_pruebas_pendientes(self): return self.modelo.buscar_por_filtro("listas", {"servicio": "enfermeria", "estado": "pendiente"})
    def atender_cita(self, id_l: str): return self.modelo.actualizar("listas", id_l, {"estado": "atendido"})
    def anular_cita(self, id_l: str): return self.modelo.actualizar("listas", id_l, {"estado": "anulado"})

    def registrar_toma_tension(self, id_l, toma: TensionEsquema):
        self.modelo.insertar("tensiones", toma.model_dump())
        self.atender_cita(id_l)

    def obtener_estudio_tensiones(self, id_c: str):
        tomas = self.modelo.buscar_por_filtro("tensiones", {"idPaciente": id_c})
        if not tomas: return {"media_sis": 0, "media_dia": 0}
        return {
            "media_sis": round(sum(t["sistolica"] for t in tomas) / len(tomas), 1),
            "media_dia": round(sum(t["diastolica"] for t in tomas) / len(tomas), 1)
        }

    def pautar_seguimiento_recurrente(self, id_c: str, tipo: str, reps: int):
        for _ in range(reps): self.registrar_en_lista(id_c, "enfermeria")