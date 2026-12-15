from typing import Literal

from pydantic import BaseModel, Field


class Salud(BaseModel):
    estado: Literal["ok"] = Field(description="Disponibilidad del servicio.")


class Consulta(BaseModel):
    pregunta: str = Field(
        description="Pregunta sobre devoluciones o envíos.",
        examples=["¿Cuál es el plazo para devolver un producto?"],
        pattern=r"\S",
    )


class Respuesta(BaseModel):
    respuesta: str = Field(description="Respuesta del manual o aviso de información ausente.")
    fuentes: list[str] = Field(description="Documentos consultados. Lista vacía si no hay respuesta.")


class EstadoEnvio(BaseModel):
    pedido_id: str = Field(description="Número de pedido consultado.")
    estado: str = Field(description="Estado simulado del envío o aviso si se desconoce.")
