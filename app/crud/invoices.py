from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from app.models.Invoice import Invoice
from app.schemas.invoice import (
    InvoiceCreate,
    InvoiceDelete,
    InvoiceUpdate,
)
from app.crud.jobs import update_invoice_job
from app.models.Job import Job
from app.schemas.job import JobInvoiceUpdate


def get_all_invoices(db: Session):
    stmt = select(Invoice)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalars().all()


def get_invoice_by_id(db: Session, data: InvoiceDelete):
    stmt = select(Invoice).where(Invoice.id == data.id)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalar_one()


def create_invoice(db: Session, data: InvoiceCreate):
    db_Invoice = Invoice(
        sk_cliente=data.sk_cliente,
        cliente_nome=data.cliente_nome,
        valor_total=data.valor_total,
        data_criacao=data.data_criacao,
        observacoes=data.observacoes,
    )
    db.add(db_Invoice)
    db.commit()
    db.refresh(db_Invoice)
    return db_Invoice


def update_invoice(db: Session, data: InvoiceUpdate):
    db_Invoice = Invoice(
        sk_cliente=data.sk_cliente,
        cliente_nome=data.cliente_nome,
        valor_total=data.valor_total,
        data_criacao=data.data_criacao,
        observacoes=data.observacoes,
    )
    stmt = (
        update(Invoice)
        .where(Invoice.id == db_Invoice.id)
        .values(
            sk_cliente=db_Invoice.sk_cliente,
            cliente_nome=db_Invoice.cliente_nome,
            valor_total=db_Invoice.valor_total,
            data_criacao=db_Invoice.data_criacao,
            observacoes=db_Invoice.observacoes,
        )
    )
    db.execute(stmt)
    db.commit()
    db.refresh(db_Invoice)
    result = select(Invoice).where(Invoice.id == data.id)
    return result


def delete_Invoice(db: Session, data: InvoiceDelete):
    update_invoice_job(db=db, data=data)
    stmt = delete(Invoice).where(Invoice.id == data.id)
    db.execute(stmt)
    db.commit()
    result = f"Trabalho excluido com sucesso"
    return result