from pydantic import BaseModel


class PriceRuleCreate(BaseModel):
    sk_cliente: int
    sk_servico: int
    valor: float

    class Config:
        from_attributes = True


class PriceRuleUpdate(BaseModel):
    sk_cliente: int
    sk_servico: int
    valor: float

    class Config:
        from_attributes = True


class PriceRuleDelete(BaseModel):
    sk_servico: int

    class Config:
        from_attributes = True


class PriceRuleResponse(BaseModel):
    sk_cliente: int
    sk_servico: int
    valor: float

    class Config:
        from_attributes = True
