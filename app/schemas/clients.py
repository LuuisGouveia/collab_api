from pydantic import BaseModel
from typing import Optional
from datetime import date


class ClientCreate(BaseModel):
    cliente_nome: str
    phone: Optional[str] = None
    address: Optional[str] = None
    email: Optional[str] = None
    data_criacao: Optional[str] = date.today()

    class Config:
        from_attributes = True


class ClientUpdate(BaseModel):
    sk_cliente: int
    cliente_nome: str
    phone: Optional[str] = None
    address: Optional[str] = None
    email: Optional[str] = None

    class Config:
        from_attributes = True


class ClientDelete(BaseModel):
    sk_cliente: int

    class Config:
        from_attributes = True


class ClientResponse(BaseModel):
    sk_cliente: int
    cliente_nome: str
    phone: Optional[str] = None
    address: Optional[str] = None
    email: Optional[str] = None
    data_criacao: Optional[str] = None

    class Config:
        from_attributes = True
