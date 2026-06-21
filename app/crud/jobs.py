from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from app.models.Job import Job
from app.schemas.job import (
    JobCreate,
    JobDelete,
    JobUpdate,
)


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
        sk_servico=data.sk_servico,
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
    stmt = (
        update(Job)
        .where(Job.id_fato == data.id_fato)
        .values(
            data_entrega=data.data_entrega,
            sk_cliente=data.sk_cliente,
            sk_servico=data.sk_servico,
            paciente_nome=data.paciente_nome,
            quantidade=data.quantidade,
            valor_unitario=data.valor_unitario,
            valor_total=data.valor_total,
            dentist_id=data.dentist_id,
        )
    )
    db.execute(stmt)
    db.commit()
    db.refresh(Job)
    result = select(Job).where(Job.id_fato == data.id_fato)
    return result


def delete_job(db: Session, data: JobDelete):
    stmt = delete(Job).where(Job.id_fato == data.id_fato)
    db.execute(stmt)
    db.commit()
    db.refresh(Job)
    result = f"Trabalho excluido com sucesso"
    return result
