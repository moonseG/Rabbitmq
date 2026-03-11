from pydantic import BaseModel

class Dosis(BaseModel):
    paciente: str
    vacuna: str
    lote: str