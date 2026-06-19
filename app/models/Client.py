from sqlalchemy import Column, Integer, String
from app.core.database import Base

class Client(Base):
    __tablename__ = 'dim_clientes'
    id = Column(Integer, primary_key=True, index=True)
    sk_cliente = Column(Integer, index=True)
    client_nome = Column(String)
    phone = Column(String)
    address = Column(String)
    email = Column(String)
    data_criacao = Column(String)