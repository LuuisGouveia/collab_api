from sqlalchemy import Column, Integer, Date, Float
from app.core.database import Base


class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    sk_cliente = Column(Integer)
    valor_total = Column(Float)
    data_criacao = Column(Date)
