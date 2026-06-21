from sqlalchemy import Column, Integer, Float
from app.core.database import Base


class PriceRule(Base):
    __tablename__ = "price_rule"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    sk_cliente = Column(Integer)
    sk_servico = Column(Integer)
    valor = Column(Float)
