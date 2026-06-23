from sqlalchemy import Column, Integer, String, Float
from app.core.database import Base


class Worktype(Base):
    __tablename__ = "worktypes"
    sk_servico = Column(Integer, primary_key=True, autoincrement=True, index=True)
    servico_descricao = Column(String)
    valor_padrao = Column(Integer, nullable=True)
