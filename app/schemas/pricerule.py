from pydantic import BaseModel


class PriceRuleCreate(BaseModel):
    sk_cliente: int
    cliente_nome: str
    sk_servico: int
    servico_descricao: str
    valor: float

    class Config:
        from_attributes = True


class PriceRuleUpdate(BaseModel):
    sk_cliente: int
    cliente_nome: str
    sk_servico: int
    servico_descricao: str
    valor: float

    class Config:
        from_attributes = True


class PriceRuleDelete(BaseModel):
    id: int

    class Config:
        from_attributes = True


class PriceRuleResponse(BaseModel):
    sk_cliente: int
    cliente_nome: str
    sk_servico: int
    servico_descricao: str
    valor: float

    class Config:
        from_attributes = True
