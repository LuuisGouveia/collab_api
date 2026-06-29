from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from app.models.Job import Job
from app.schemas.job import (
    JobCreate,
    JobDelete,
    JobUpdate,
    JobInvoiceUpdate,
)
from app.schemas.invoice import InvoiceDelete

def get_all_jobs(db: Session):
    stmt = select(Job)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalars().all()


def get_job_by_id(db: Session, data: JobDelete):
    stmt = select(Job).where(Job.id_fato == data.id_fato)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalar_one()


def create_job(db: Session, data: JobCreate):
    db_Job = Job(
        data_entrega=data.data_entrega,
        sk_cliente=data.sk_cliente,
        cliente_nome=data.cliente_nome,
        sk_servico=data.sk_servico,
        servico_descricao=data.servico_descricao,
        paciente_nome=data.paciente_nome,
        quantidade=data.quantidade,
        valor_unitario=data.valor_unitario,
        valor_total=data.valor_total,
        dentist_id=data.dentist_id,
        invoice_id=data.invoice_id,
        )
    db.add(db_Job)
    db.commit()
    db.refresh(db_Job)
    result = select(Job).where(Job.id_fato == db_Job.id_fato)
    return result


def update_job(db: Session, data: JobUpdate):
    
    db_Job = Job(
        id_fato=data.id_fato,
        data_entrega=data.data_entrega,
        sk_cliente=data.sk_cliente,
        cliente_nome=data.cliente_nome,
        sk_servico=data.sk_servico,
        servico_descricao=data.servico_descricao,
        paciente_nome=data.paciente_nome,
        quantidade=data.quantidade,
        valor_unitario=data.valor_unitario,
        valor_total=data.valor_total,
        dentist_id=data.dentist_id,
        invoice_id=data.invoice_id,
        )
    stmt = (
        update(Job)
        .where(Job.id_fato == db_Job.id_fato)
        .values(
            data_entrega=db_Job.data_entrega,
            sk_cliente=db_Job.sk_cliente,
            cliente_nome=db_Job.cliente_nome,
            sk_servico=data.sk_servico,
            servico_descricao=db_Job.servico_descricao,
            paciente_nome=db_Job.paciente_nome,
            quantidade=db_Job.quantidade,
            valor_unitario=db_Job.valor_unitario,
            valor_total=db_Job.valor_total,
            dentist_id=db_Job.dentist_id,
            invoice_id=db_Job.invoice_id,
        )
    )
    db.execute(stmt)
    db_Job=db.merge(db_Job)
    db.commit()
    db.refresh(db_Job)
    return db_Job

def update_invoice_job(db: Session, data: InvoiceDelete):

    
    stmt = (
        update(Job)
        .where(Job.invoice_id == data.id)
        .values(
            invoice_id=None
        )
    )
    db.execute(stmt)
    db.commit()
    return f'Trabalho desvinculado de Nota'



def delete_job(db: Session, data: JobDelete):
    stmt = delete(Job).where(Job.id_fato == data.id_fato)
    db.execute(stmt)
    db.commit()
    db.refresh(Job)
    result = f"Trabalho excluido com sucesso"
    return result
