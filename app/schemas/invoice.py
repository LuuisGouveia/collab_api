from pydantic import BaseModel
from datetime import datetime


class InvoiceCreate(BaseModel):
    sk_cliente: int
    cliente_nome: str
    valor_total: float
    data_criacao: str
    observacoes: str

    class Config:
        from_attributes: True


class InvoiceUpdate(BaseModel):
    id: int
    sk_cliente: int
    cliente_nome: str
    valor_total: float
    data_criacao: str
    observacoes: str

    class Config:
        from_attributes: True


class InvoiceDelete(BaseModel):
    id: int

    class Config:
        from_attributes: True


class InvoiceResponse(BaseModel):
    id: int
    sk_cliente: int
    cliente_nome: str
    valor_total: float
    data_criacao: datetime
    observacoes: str

    class Config:
        from_attributes: True
