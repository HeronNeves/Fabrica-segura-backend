from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class DadosSensorCreate(BaseModel):
    temperatura: float
    chama_detectada: bool
    gas_detectado: Optional[bool] = False
    gas_analogico: Optional[int] = 0
    localizacao: Optional[str] = "Galpão Principal"

class DadosSensorResponse(BaseModel):
    id: int
    temperatura: float
    chama_detectada: bool
    gas_detectado: bool
    gas_analogico: int
    localizacao: str
    data_hora: datetime

    class Config:
        from_attributes = True