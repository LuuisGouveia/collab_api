from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from app.models.Invoice import Invoice
from app.schemas.invoice import (
    InvoiceCreate,
    InvoiceDelete,
    InvoiceUpdate,
)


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
        valor_total=data.valor_total,
        data_criacao=data.data_criacao,
        observacoes=data.observacoes,
    )
    db.add(db_Invoice)
    db.commit()
    db.refresh(db_Invoice)
    result = select(Invoice).where(Invoice.id == db_Invoice.id)
    return result


def update_invoice(db: Session, data: InvoiceUpdate):
    stmt = (
        update(Invoice)
        .where(Invoice.id == data.id)
        .values(
            sk_cliente=data.sk_cliente,
            cliente_nome=data.cliente_nome,
            valor_total=data.valor_total,
            data_criacao=data.data_criacao,
            observacoes=data.observacoes,
        )
    )
    db.execute(stmt)
    db.commit()
    db.refresh(Invoice)
    result = select(Invoice).where(Invoice.id == data.id)
    return result


def delete_Invoice(db: Session, data: InvoiceDelete):
    stmt = delete(Invoice).where(Invoice.id == data.id)
    db.execute(stmt)
    db.commit()
    db.refresh(Invoice)
    result = f"Trabalho excluido com sucesso"
    return result
