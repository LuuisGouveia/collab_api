from pydantic import BaseModel
from datetime import datetime


class JobCreate(BaseModel):
    data_entrega: datetime | str | None = None
    sk_cliente: int
    sk_servico: int
    paciente_nome: str
    quantidade: int
    valor_unitario: float
    valor_total: float
    dentist_id: int | None = None
    invoice_id: int | None = None

    class Config:
        from_attributes: True


class JobUpdate(BaseModel):
    id_fato: int
    data_entrega: datetime | str | None = None
    sk_cliente: int
    cliente_nome: str
    sk_servico: int
    servico_descricao: str
    paciente_nome: str
    quantidade: int
    valor_unitario: float
    valor_total: float
    dentist_id: int | None = None
    invoice_id: int | None = None

    class Config:
        from_attributes: True


class JobDelete(BaseModel):
    id_fato: int

    class Config:
        from_attributes: True


class JobResponse(BaseModel):
    id_fato: int
    data_entrega: datetime | str | None = None
    sk_cliente: int
    cliente_nome: str
    sk_servico: int
    servico_descricao: str
    paciente_nome: str
    quantidade: int
    valor_unitario: float
    valor_total: float
    dentist_id: int | None = None
    invoice_id: int | None = None

    class Config:
        from_attributes: True

class JobInvoiceUpdate(BaseModel):
    invoice_id: int

    class Config:
        from_attributes: True