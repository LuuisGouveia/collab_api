from sqlalchemy import Column, Integer, String
from app.core.database import Base


class Worktype(Base):
    __tablename__ = "dim_servicos"
    sk_servico = Column(Integer, primary_key=True, autoincrement=True, index=True)
    servico_descricao = Column(String)
