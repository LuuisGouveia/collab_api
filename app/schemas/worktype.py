from pydantic import BaseModel
from typing import Optional

class WorkTypeCreate(BaseModel):
    servico_descricao: str
    valor_padrao: Optional[int] | None = None
    class Config:
        from_attributes = True


class WorkTypeUpdate(BaseModel):
    sk_servico: int
    servico_descricao: str
    valor_padrao: Optional[int] | None = None

    class Config:
        from_attributes = True


class WorkTypeDelete(BaseModel):
    sk_servico: int

    class Config:
        from_attributes = True


class WorkTypeResponse(BaseModel):
    sk_servico: int
    servico_descricao: str
    valor_padrao: Optional[int] | None = None

    class Config:
        from_attributes = True
