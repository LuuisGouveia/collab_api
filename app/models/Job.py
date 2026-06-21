from sqlalchemy import Column, Integer, String, Date, Float
from app.core.database import Base


class Job(Base):
    __tablename__ = "job_sales"
    id_fato = Column(Integer, primary_key=True, autoincrement=True, index=True)
    data_entrega = Column(Date)
    sk_cliente = Column(Integer)
    sk_servico = Column(Integer)
    paciente_nome = Column(String)
    quantidade = Column(Integer)
    valor_unitario = Column(Float)
    valor_total = Column(Float)
    dentist_id = Column(Integer)
    invoice_id = Column(Integer)
