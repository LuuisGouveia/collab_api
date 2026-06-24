from sqlalchemy import Column, Integer, Date, Float, String
from app.core.database import Base


class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    sk_cliente = Column(Integer)
    cliente_nome = Column(String)
    valor_total = Column(Float)
    data_criacao = Column(String)
    observacoes = Column(String)
