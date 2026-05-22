from pydantic import BaseModel, Field, field_validator
from datetime import datetime

class PacienteEsquema(BaseModel):
    id: str
    nombre: str = Field(..., min_length=2)
    apellidos: str = Field(..., min_length=2)
    genero: str  # Restricción FHIR Patient [male, female, other, unknown]
    fechaNacimiento: datetime

    @field_validator('genero')
    @classmethod
    def validar_genero_fhir(cls, v):
        opciones_fhir = ['male', 'female', 'other', 'unknown']
        if v.lower().strip() not in opciones_fhir:
            raise ValueError(f"Género inválido (FHIR). Opciones: {opciones_fhir}")
        return v.lower().strip()