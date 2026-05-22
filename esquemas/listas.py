from pydantic import BaseModel, Field, field_validator
from datetime import datetime

class ListaEsquema(BaseModel):
    idPaciente: str
    fecha_prevista: datetime
    servicio: str  # 'consulta' o 'enfermeria'
    estado: str = "pendiente"  # 'pendiente', 'atendido', 'anulado'

    @field_validator('servicio')
    @classmethod
    def validar_servicio(cls, v):
        if v.lower() not in ['consulta', 'enfermeria']:
            raise ValueError("Servicio debe ser 'consulta' o 'enfermeria'")
        return v.lower()

    @field_validator('estado')
    @classmethod
    def validar_estado(cls, v):
        if v.lower() not in ['pendiente', 'atendido', 'anulado']:
            raise ValueError("Estado debe ser 'pendiente', 'atendido' o 'anulado'")
        return v.lower()