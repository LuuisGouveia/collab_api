from sqlalchemy import Column, Integer, String
from app.core.database import Base


class Client(Base):
    __tablename__ = "dim_clientes"
    sk_cliente = Column(Integer, primary_key=True, autoincrement=True, index=True)
    cliente_nome = Column(String)
    phone = Column(String)
    email = Column(String)
    address = Column(String)
    data_criacao = Column(String)
