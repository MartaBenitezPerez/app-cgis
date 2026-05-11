from pydantic import BaseModel, Field, field_validator
from datetime import datetime

class PacienteAltaEsquema(BaseModel):
    id: str
    nombre: str = Field(..., min_length=2)
    género: str
    fechaNacimiento: str

    @field_validator('género')
    @classmethod
    def validar_genero(cls, v):
        opciones = ['masculino', 'femenino', 'otro']
        if v.lower() not in opciones:
            raise ValueError(f'Género debe ser: {opciones}')
        return v.lower()

    @field_validator('fechaNacimiento')
    @classmethod
    def validar_fecha(cls, v):
        try:
            datetime.strptime(v, '%Y-%m-%d')
            return v
        except ValueError:
            raise ValueError('Formato fecha: YYYY-MM-DD')

class PacienteBajaEsquema(BaseModel):
    id_mongo: str = Field(..., min_length=24, max_length=24)
    id_custom: str