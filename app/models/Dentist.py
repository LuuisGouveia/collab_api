from sqlalchemy import Column, Integer, String
from app.core.database import Base


class Dentist(Base):
    __tablename__ = "dentists"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    sk_cliente = Column(Integer)
    cliente_nome = Column(String)
    name = Column(String)

