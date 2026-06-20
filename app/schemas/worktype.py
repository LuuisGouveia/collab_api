from pydantic import BaseModel


class WorkTypeCreate(BaseModel):
    servico_descricao: str

    class Config:
        from_attributes = True


class WorkTypeUpdate(BaseModel):
    sk_servico: int
    servico_descricao: str

    class Config:
        from_attributes = True


class WorkTypeDelete(BaseModel):
    sk_servico: int

    class Config:
        from_attributes = True


class WorkTypeResponse(BaseModel):
    sk_servico: int
    servico_descricao: str

    class Config:
        from_attributes = True
