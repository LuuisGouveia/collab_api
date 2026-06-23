from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from app.models.Dentist import Dentist
from app.schemas.dentist import DentistCreate, DentistUpdate, DentistDelete

def get_all_dentists(db: Session):
    stmt = select(Dentist).order_by(Dentist.id)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalars().all()


def get_dentist_by_id(db: Session, data: Dentist):
    stmt = select(Dentist).where(Dentist.id == data.id)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalar_one_or_none()


def create_dentist(db: Session, Dentist: DentistCreate):
    db_Dentist = Dentist(
        sk_cliente=Dentist.sk_cliente,
        cliente_nome=Dentist.cliente_nome,
        name=Dentist.name,

    )
    db.add(db_Dentist)
    db.commit()
    db.refresh(db_Dentist)
    result = (
        select(Dentist)
        .where(Dentist.id == db_Dentist.id)
        .order_by(db_Dentist.id)
    )
    return result


def update_dentist(db: Session, Dentist: DentistUpdate):
    db_Dentist = Dentist(
        sk_cliente=Dentist.sk_cliente,
        cliente_nome=Dentist.cliente_nome,
        name=Dentist.name,

    )
    stmt = (
        update(Dentist)
        .where(Dentist.id == db_Dentist.id)
        .values(
                sk_cliente=db_Dentist.sk_cliente,
                cliente_nome=db_Dentist.cliente_nome,
                name=db_Dentist.name,
        )
    )
    db.execute(stmt)
    db.commit()
    db.refresh(db_Dentist)
    return db_Dentist


def delete_dentist(db: Session, Dentist: DentistDelete):
    stmt = delete(Dentist).where(Dentist.id == Dentist.id)
    db.execute(stmt)
    db.commit()
    db.refresh(Dentist)
    result = f"Dentista excluido com sucesso"
    return result
