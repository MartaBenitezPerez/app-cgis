from pydantic import BaseModel, Field
from datetime import datetime

class TensionEsquema(BaseModel):
    idPaciente: str
    sistolica: int = Field(..., ge=40, le=250)
    diastolica: int = Field(..., ge=30, le=150)
    metodo: str  # LOINC
    sitio: str = "Wrist left"  # LOINC
    brazalete: str = "Adult standard"  # LOINC
    dispositivo: str = "Automated device"  # LOINC
    estado: str = "final"  # FHIR Observation state
    fecha: datetime = Field(default_factory=datetime.now)
    valoracion: str
    valorEnRango: bool