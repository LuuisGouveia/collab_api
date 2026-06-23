from pydantic import BaseModel
from typing import Optional
from datetime import date


class DentistCreate(BaseModel):
    sk_cliente: int
    cliente_nome: str
    name: str

    class Config:
        from_attributes = True


class DentistUpdate(BaseModel):
    sk_cliente: int
    cliente_nome: str
    name: str
    class Config:
        from_attributes = True


class DentistDelete(BaseModel):
    id: int

    class Config:
        from_attributes = True


class DentistResponse(BaseModel):
    id: int
    sk_cliente: int
    cliente_nome: str
    name: str

    class Config:
        from_attributes = True
