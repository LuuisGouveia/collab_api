from pydantic import BaseModel
from datetime import datetime


class InvoiceCreate(BaseModel):
    sk_cliente: int
    valor_total: float

    class Config:
        from_attributes: True


class InvoiceUpdate(BaseModel):
    id: int
    sk_cliente: int
    valor_total: float

    class Config:
        from_attributes: True


class InvoiceDelete(BaseModel):
    id: int

    class Config:
        from_attributes: True


class InvoiceResponse(BaseModel):
    id: int
    sk_cliente: int
    valor_total: float
    data_criacao: datetime | str | None = None

    class Config:
        from_attributes: True
