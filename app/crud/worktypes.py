from sqlalchemy.orm import Session
from sqlalchemy import select, update, delete
from app.models.WorkType import Worktype
from app.schemas.worktype import (
    WorkTypeCreate,
    WorkTypeDelete,
    WorkTypeUpdate,
)


def get_all_worktypes(db: Session):
    stmt = select(Worktype)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalars().all()


def get_worktype_by_id(db: Session, data: WorkTypeDelete):
    stmt = select(Worktype).where(Worktype.sk_servico == data.sk_servico)
    result = db.execute(stmt)
    print("result carregado")
    return result.scalar_one()


def create_worktype(db: Session, worktype: WorkTypeCreate):
    db_worktype = Worktype(
        servico_descricao=worktype.servico_descricao,
    )
    db.add(db_worktype)
    db.commit()
    db.refresh(db_worktype)
    result = select(Worktype).where(Worktype.sk_servico == db_worktype.sk_servico)
    return result


def update_worktype(db: Session, worktype: WorkTypeUpdate):
    stmt = (
        update(Worktype)
        .where(Worktype.sk_servico == worktype.sk_servico)
        .values(
            servico_descricao=worktype.servico_descricao,
        )
    )
    db.execute(stmt)
    db.commit()
    db.refresh(Worktype)
    result = select(Worktype).where(Worktype.sk_servico == worktype.sk_servico)
    return result


def delete_worktype(db: Session, worktype: WorkTypeDelete):
    stmt = delete(Worktype).where(Worktype.sk_servico == worktype.sk_servico)
    db.execute(stmt)
    db.commit()
    db.refresh(Worktype)
    result = f"worktypee excluido com sucesso"
    return result
