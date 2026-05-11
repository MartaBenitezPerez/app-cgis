from pydantic import BaseModel, Field, field_validator
from datetime import datetime

class TensionAltaEsquema(BaseModel):
    idPaciente: str
    sistolica: int = Field(..., ge=40, le=250)
    diastolica: int = Field(..., ge=30, le=150)
    metodo: str = "Auscultation"
    fecha: datetime = Field(default_factory=datetime.now)
    valoracion: str = "Normal"

class TensionBajaEsquema(BaseModel):
    id_tension_mongo: str = Field(..., min_length=24, max_length=24)