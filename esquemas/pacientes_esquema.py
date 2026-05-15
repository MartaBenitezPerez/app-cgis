from pydantic import BaseModel, Field, field_validator
from datetime import datetime

class PacienteAltaEsquema(BaseModel):
    id: str
    nombre: str = Field(..., min_length=2)
    género: str 
    fechaNacimiento: datetime

    @field_validator('género')
    @classmethod
    def validar_genero(cls, v):
        opciones = ['masculino', 'femenino', 'otro']
        if v.lower().strip() not in opciones:
            raise ValueError(f'Género inválido. Debe ser: {opciones}')
        return v.lower().strip()

class PacienteBajaEsquema(BaseModel):
    id_mongo: str = Field(..., min_length=24, max_length=24)
    id_custom: str