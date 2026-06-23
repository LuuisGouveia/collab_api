from sqlalchemy import Column, Integer, Float, String
from app.core.database import Base


class PriceRule(Base):
    __tablename__ = "price_rule"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    sk_cliente = Column(Integer)
    cliente_nome = Column(String)
    sk_servico = Column(Integer)
    servico_descricao = Column(String)
    valor = Column(Float)
