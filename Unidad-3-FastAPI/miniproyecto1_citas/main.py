from datetime import date, time
from typing import Optional

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()

# ---------------------------------------------------------------------------
# Modelos Pydantic
# ---------------------------------------------------------------------------
class Cita(BaseModel):
    """Representa una cita médica tal como se almacena (con id)."""

    id: int = Field(description="Identificador único de la cita")
    paciente: str = Field(min_length=3, description="Nombre del paciente")
    doctor: str = Field(description="Doctor asignado")
    especialidad: str = Field(description="Especialidad médica")
    fecha: date = Field(description="Fecha de la cita (YYYY-MM-DD)")
    hora: time = Field(description="Hora de la cita (HH:MM)")
    confirmada: bool = Field(default=False, description="Si la cita está confirmada")

class CitaEntrada(BaseModel):
    """Datos que el usuario envía al crear una cita (sin id: lo genera la API)."""
    paciente: str = Field(min_length=3)
    doctor: str
    especialidad: str
    fecha: date
    hora: time

_citas: list[Cita] = [
    Cita(id=1, paciente="Ana Pérez", doctor="Dra. Soto", especialidad="Cardiología",
         fecha=date(2026, 12, 10), hora=time(9, 0), confirmada=True),
    Cita(id=2, paciente="Luis Rojas", doctor="Dr. Vera", especialidad="Pediatría",
         fecha=date(2026, 12, 11), hora=time(10, 30), confirmada=False),
    Cita(id=3, paciente="Carla Muñoz", doctor="Dra. Soto", especialidad="Cardiología",
         fecha=date(2026, 12, 12), hora=time(15, 0), confirmada=True),
]

@app.get("/")
def raiz():
    return {"mensaje" : "API de Citas Médicas"}

@app.get("/citas", response_model=list[Cita], tags=["Citas"])
def listar_citas(
    doctor: Optional[str] = None,
    especialidad: Optional[str] = None,
):
    """Lista todas las citas.

    Filtros opcionales por query parameter:
      - /citas?doctor=Dra. Soto
      - /citas?especialidad=Cardiología
    """
    resultado = _citas
    if doctor:
        resultado = [c for c in resultado if doctor.lower() in c.doctor.lower()]
    if especialidad:
        resultado = [c for c in resultado if especialidad.lower() in c.especialidad.lower()]
    return resultado